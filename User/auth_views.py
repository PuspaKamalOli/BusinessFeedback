from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import IntegrityError
from django.core.paginator import Paginator
from django.db.models import Q
import json
import requests
import logging
import re
from django.contrib.auth.models import User
from Business.models import Businesses
from User.models import UserProfile
from BusinessFeedback.validators import sanitize_input, validate_password_strength

logger = logging.getLogger('BusinessFeedback')

def user_register(request):
    """User registration view with enhanced security"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Sanitize all input data
            for key, value in data.items():
                if isinstance(value, str):
                    data[key] = sanitize_input(value)
            
            # Validate required fields
            required_fields = ['username', 'email', 'password1', 'password2']
            for field in required_fields:
                if not data.get(field):
                    return JsonResponse({
                        'success': False,
                        'message': f'{field} is required'
                    }, status=400)
            
            # Validate email format
            try:
                validate_email(data['email'])
            except ValidationError:
                return JsonResponse({
                    'success': False,
                    'message': 'Please provide a valid email address'
                }, status=400)
            
            # Validate username format
            if not re.match(r'^[a-zA-Z0-9_]{3,30}$', data['username']):
                return JsonResponse({
                    'success': False,
                    'message': 'Username must be 3-30 characters long and contain only letters, numbers, and underscores'
                }, status=400)
            
            # Check if passwords match
            if data['password1'] != data['password2']:
                return JsonResponse({
                    'success': False,
                    'message': 'Passwords do not match'
                }, status=400)
            
            # Validate password strength
            try:
                validate_password_strength(data['password1'])
            except ValidationError as e:
                return JsonResponse({
                    'success': False,
                    'message': str(e)
                }, status=400)
            
            # Check if username or email already exists
            if User.objects.filter(username=data['username']).exists():
                return JsonResponse({
                    'success': False,
                    'message': 'Username already exists'
                }, status=400)
            
            if User.objects.filter(email=data['email']).exists():
                return JsonResponse({
                    'success': False,
                    'message': 'Email already exists'
                }, status=400)
            
            # Create user directly without OTP verification
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password1'],
                first_name=data.get('first_name', ''),
                last_name=data.get('last_name', ''),
                is_active=True  # Activate user immediately
            )
            
            # Auto-login after registration
            login(request, user)
            
            logger.info(f"New user registered: {user.username} ({user.email})")
            
            return JsonResponse({
                'success': True,
                'message': 'Registration successful! Welcome to BusinessFeedback.',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'full_name': f"{user.first_name} {user.last_name}".strip() or user.username
                },
                'redirect_url': '/'
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'message': 'Invalid JSON data'
            }, status=400)
        except IntegrityError as e:
            logger.error(f"Registration integrity error: {e}")
            return JsonResponse({
                'success': False,
                'message': 'Registration failed due to data conflict. Please try again.'
            }, status=400)
        except Exception as e:
            logger.error(f"Registration error: {e}")
            return JsonResponse({
                'success': False,
                'message': 'Registration failed. Please try again.'
            }, status=500)
    
    return render(request, 'auth/user_register.html')

def user_login(request):
    """User login view with enhanced security"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Sanitize input
            username = sanitize_input(data.get('username', ''))
            password = data.get('password', '')
            
            if not username or not password:
                return JsonResponse({
                    'success': False,
                    'message': 'Username and password are required'
                }, status=400)
            
            # Rate limiting check (basic implementation)
            client_ip = request.META.get('REMOTE_ADDR')
            login_attempts_key = f"login_attempts:{client_ip}"
            
            # Authenticate user
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                if user.is_active:
                    login(request, user)
                    logger.info(f"User logged in: {user.username} from {client_ip}")
                    
                    return JsonResponse({
                        'success': True,
                        'message': 'Login successful!',
                        'user': {
                            'id': user.id,
                            'username': user.username,
                            'email': user.email,
                            'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
                            'is_business_owner': user.owned_businesses.exists()
                        }
                    })
                else:
                    logger.warning(f"Login attempt for disabled account: {username} from {client_ip}")
                    return JsonResponse({
                        'success': False,
                        'message': 'Account is disabled'
                    }, status=400)
            else:
                logger.warning(f"Failed login attempt for: {username} from {client_ip}")
                return JsonResponse({
                    'success': False,
                    'message': 'Invalid username or password'
                }, status=400)
                
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'message': 'Invalid JSON data'
            }, status=400)
        except Exception as e:
            logger.error(f"Login error: {e}")
            return JsonResponse({
                'success': False,
                'message': 'Login failed. Please try again.'
            }, status=500)
    
    return render(request, 'auth/user_login.html')

def business_register(request):
    """Business registration view with enhanced security"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Sanitize all input data
            for key, value in data.items():
                if isinstance(value, str):
                    data[key] = sanitize_input(value)
            
            # Validate required fields
            required_fields = ['username', 'email', 'password1', 'password2', 'business_name', 'business_type']
            for field in required_fields:
                if not data.get(field):
                    return JsonResponse({
                        'success': False,
                        'message': f'{field} is required'
                    }, status=400)
            
            # Validate email format
            try:
                validate_email(data['email'])
            except ValidationError:
                return JsonResponse({
                    'success': False,
                    'message': 'Please provide a valid email address'
                }, status=400)
            
            # Validate username format
            if not re.match(r'^[a-zA-Z0-9_]{3,30}$', data['username']):
                return JsonResponse({
                    'success': False,
                    'message': 'Username must be 3-30 characters long and contain only letters, numbers, and underscores'
                }, status=400)
            
            # Validate business name
            if len(data['business_name']) < 2 or len(data['business_name']) > 100:
                return JsonResponse({
                    'success': False,
                    'message': 'Business name must be between 2 and 100 characters'
                }, status=400)
            
            # Check if passwords match
            if data['password1'] != data['password2']:
                return JsonResponse({
                    'success': False,
                    'message': 'Passwords do not match'
                }, status=400)
            
            # Validate password strength
            try:
                validate_password_strength(data['password1'])
            except ValidationError as e:
                return JsonResponse({
                    'success': False,
                    'message': str(e)
                }, status=400)
            
            # Check if username or email already exists
            if User.objects.filter(username=data['username']).exists():
                return JsonResponse({
                    'success': False,
                    'message': 'Username already exists'
                }, status=400)
            
            if User.objects.filter(email=data['email']).exists():
                return JsonResponse({
                    'success': False,
                    'message': 'Email already exists'
                }, status=400)
            
            # Check if business name already exists
            if Businesses.objects.filter(name=data['business_name']).exists():
                return JsonResponse({
                    'success': False,
                    'message': 'Business name already exists'
                }, status=400)
            
            # Create user account
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password1'],
                first_name=data.get('first_name', ''),
                last_name=data.get('last_name', ''),
                is_active=True
            )
            
            # Create business
            business = Businesses.objects.create(
                name=data['business_name'],
                description=data.get('business_description', ''),
                location=data.get('business_location', ''),
                contact_email=data['email'],
                contact_phone=data.get('business_phone', ''),
                website=data.get('business_website', ''),
                business_type=data['business_type'],
                established_date=data.get('established_date'),
                owner=user
            )
            
            # Auto-login after registration
            login(request, user)
            
            logger.info(f"New business registered: {business.name} by {user.username} ({user.email})")
            
            return JsonResponse({
                'success': True,
                'message': 'Business registration successful! Welcome to BusinessFeedback.',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
                    'is_business_owner': True
                },
                'business': {
                    'id': business.id,
                    'name': business.name,
                    'type': business.business_type
                },
                'redirect_url': '/'
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'message': 'Invalid JSON data'
            }, status=400)
        except IntegrityError as e:
            logger.error(f"Business registration integrity error: {e}")
            return JsonResponse({
                'success': False,
                'message': 'Business registration failed due to data conflict. Please try again.'
            }, status=400)
        except Exception as e:
            logger.error(f"Business registration error: {e}")
            return JsonResponse({
                'success': False,
                'message': 'Business registration failed. Please try again.'
            }, status=500)
    
    return render(request, 'auth/business_register.html')

@csrf_exempt
@require_http_methods(["POST"])
def user_logout(request):
    """User logout view"""
    try:
        logout(request)
        return JsonResponse({
            'success': True,
            'message': 'Logged out successfully'
        })
    except Exception as e:
        logger.error(f"Error during logout: {e}")
        return JsonResponse({
            'success': False,
            'message': 'An error occurred during logout'
        }, status=500)

@login_required
def user_profile(request):
    """User profile view"""
    # Refresh user from database to ensure we have the latest data
    user = request.user
    user.refresh_from_db()
    
    # Get or create user profile
    try:
        user_profile_obj = user.userprofile
        # Refresh from database to get latest data
        user_profile_obj.refresh_from_db()
    except UserProfile.DoesNotExist:
        # Create a profile if it doesn't exist
        user_profile_obj = UserProfile.objects.create(user=user)
    except Exception as e:
        logger.error(f"Error loading user profile: {e}")
        user_profile_obj = None
    
    # Debug logging
    if user_profile_obj:
        logger.info(f"Profile loaded for {user.username}: phone={user_profile_obj.phone_number}, profession={user_profile_obj.profession}, address={user_profile_obj.address[:50] if user_profile_obj.address else 'None'}")
    
    # Get user's feedbacks
    from Feedback.models import Feedbacks
    user_feedbacks = Feedbacks.objects.filter(user__username=user.username).order_by('-created_at')[:10]
    
    # Calculate user's statistics
    total_feedbacks = Feedbacks.objects.filter(user__username=user.username).count()
    
    # Calculate average rating given
    feedbacks_with_rating = Feedbacks.objects.filter(user__username=user.username, rating__isnull=False)
    if feedbacks_with_rating.exists():
        avg_rating_given = sum(f.rating for f in feedbacks_with_rating) / feedbacks_with_rating.count()
    else:
        avg_rating_given = 0.0
    
    # Check if user is a business owner
    user_has_business = False
    try:
        if hasattr(user, 'owned_businesses'):
            user_has_business = user.owned_businesses.exists()
        else:
            user_has_business = Businesses.objects.filter(owner=user).exists()
    except:
        pass
    
    context = {
        'user': user,
        'user_profile': user_profile_obj,  # Add profile object to context
        'user_feedbacks': user_feedbacks,
        'total_feedbacks': total_feedbacks,
        'avg_rating_given': round(avg_rating_given, 1),
        'is_business_owner': user_has_business,
        'user_has_business': user_has_business  # For template compatibility
    }
    
    return render(request, 'auth/user_profile.html', context)

@login_required
def edit_profile(request):
    """Edit user profile view - detects if user or business owner"""
    # Check if user is a business owner
    is_business_owner = False
    business = None
    try:
        if hasattr(request.user, 'owned_businesses'):
            is_business_owner = request.user.owned_businesses.exists()
            if is_business_owner:
                business = request.user.owned_businesses.first()
        else:
            # Fallback check
            business = Businesses.objects.filter(owner=request.user).first()
            is_business_owner = business is not None
    except:
        pass
    
    # If business owner and no profile_type specified, redirect to business edit or show business form
    # BUT only on GET requests - POST requests should always go to user profile edit
    if is_business_owner and request.method == 'GET' and request.GET.get('type') != 'user':
        return edit_business_profile(request)
    
    # Regular user profile editing
    if request.method == 'POST':
        try:
            user = request.user
            profile = None  # Initialize profile variable
                    
            # Handle FormData (from multipart/form-data request)
            # Check if content type is JSON or FormData
            if request.content_type and 'application/json' in request.content_type:
                # Handle JSON request
                data = json.loads(request.body)
                
                # Update user fields
                user.first_name = data.get('first_name', user.first_name)
                user.last_name = data.get('last_name', user.last_name)
                user.email = data.get('email', user.email)
                
                # Get or create user profile for extended fields
                profile, created = UserProfile.objects.get_or_create(user=user)
                
                # Update extended fields in UserProfile
                profile.phone_number = data.get('phone_number', profile.phone_number or '')
                profile.profession = data.get('profession', profile.profession or '')
                profile.address = data.get('address', profile.address or '')
                profile.bio = data.get('bio', profile.bio or '')
                if data.get('date_of_birth'):
                    from datetime import datetime
                    try:
                        profile.date_of_birth = datetime.strptime(data.get('date_of_birth'), '%Y-%m-%d').date()
                    except (ValueError, TypeError):
                        pass
                profile.email_notifications = data.get('email_notifications', profile.email_notifications)
                profile.sms_notifications = data.get('sms_notifications', profile.sms_notifications)
                
                profile.save()
            else:
                # Handle FormData request
                # Update user fields from POST data
                if 'first_name' in request.POST:
                    user.first_name = request.POST.get('first_name', '')
                if 'last_name' in request.POST:
                    user.last_name = request.POST.get('last_name', '')
                if 'email' in request.POST:
                    user.email = request.POST.get('email', '')
                
                # Get or create user profile for extended fields
                profile, created = UserProfile.objects.get_or_create(user=user)
                if created:
                    logger.info(f"Created new UserProfile for {user.username}")
                else:
                    logger.info(f"Found existing UserProfile for {user.username}")
                
                # Log all POST data for debugging
                logger.info(f"POST data keys: {list(request.POST.keys())}")
                for key in ['phone_number', 'profession', 'address', 'bio']:
                    if key in request.POST:
                        val = request.POST.get(key, '')
                        logger.info(f"  {key} from POST: '{val[:50] if val else '(empty)'}'")
                
                # Update extended fields in UserProfile - always update if in POST
                if 'phone_number' in request.POST:
                    phone_val = request.POST.get('phone_number', '').strip()
                    profile.phone_number = phone_val if phone_val else None
                    logger.info(f"Setting phone_number: '{phone_val}' -> '{profile.phone_number}'")
                
                if 'profession' in request.POST:
                    profession_val = request.POST.get('profession', '').strip()
                    profile.profession = profession_val if profession_val else None
                    logger.info(f"Setting profession: '{profession_val}' -> '{profile.profession}'")
                
                if 'address' in request.POST:
                    address_val = request.POST.get('address', '').strip()
                    profile.address = address_val if address_val else None
                    logger.info(f"Setting address: '{address_val[:50] if address_val else 'None'}' -> '{profile.address[:50] if profile.address else 'None'}'")
                
                if 'bio' in request.POST:
                    bio_val = request.POST.get('bio', '').strip()
                    profile.bio = bio_val if bio_val else None
                    logger.info(f"Setting bio: '{bio_val[:50] if bio_val else 'None'}'")
                
                if 'date_of_birth' in request.POST:
                    date_str = request.POST.get('date_of_birth', '')
                    if date_str:
                        from datetime import datetime
                        try:
                            profile.date_of_birth = datetime.strptime(date_str, '%Y-%m-%d').date()
                        except (ValueError, TypeError):
                            pass  # Keep existing date if parsing fails
                
                if 'email_notifications' in request.POST:
                    profile.email_notifications = request.POST.get('email_notifications') in ['on', 'true', 'True', '1']
                
                if 'sms_notifications' in request.POST:
                    profile.sms_notifications = request.POST.get('sms_notifications') in ['on', 'true', 'True', '1']
                
                # Handle profile picture upload
                if 'profile_picture' in request.FILES:
                    profile.profile_picture = request.FILES['profile_picture']
                
                # Save the profile
                try:
                    profile.save()
                    # Refresh to ensure we get the saved values
                    profile.refresh_from_db()
                    logger.info(f"✅ Profile SAVED successfully: phone='{profile.phone_number}', profession='{profile.profession}', address='{profile.address[:50] if profile.address else 'None'}'")
                except Exception as e:
                    logger.error(f"❌ ERROR saving profile: {e}")
                    raise
            
            # Save the user object
            try:
                user.save()
                logger.info(f"User profile saved for {user.username}")
            except Exception as save_error:
                logger.error(f"Error saving user profile: {save_error}")
                raise
            
            # Refresh user from database to ensure we have the latest data
            user.refresh_from_db()
            
            # Get profile data for response - ensure we have the profile
            if not profile:
                try:
                    profile = user.userprofile
                except UserProfile.DoesNotExist:
                    profile = None
            
            if profile:
                profile.refresh_from_db()
                phone = profile.phone_number or ''
                profession = profile.profession or ''
                address = profile.address or ''
                bio = profile.bio or ''
                logger.info(f"Profile data after refresh: phone={phone}, profession={profession}, address={address[:50] if address else 'None'}")
            else:
                phone = profession = address = bio = ''
                logger.warning(f"No profile found for user {user.username}")
            
            return JsonResponse({
                'success': True,
                'message': 'Profile updated successfully!',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
                    'profession': profession,
                    'address': address,
                    'bio': bio
                }
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'message': 'Invalid JSON data'
            }, status=400)
        except Exception as e:
            logger.error(f"Profile update error: {e}")
            return JsonResponse({
                'success': False,
                'message': f'Profile update failed: {str(e)}'
            }, status=500)
    
    # Get or create user profile for template
    try:
        user_profile_obj = request.user.userprofile
        user_profile_obj.refresh_from_db()  # Refresh to get latest data
    except UserProfile.DoesNotExist:
        # Create a profile if it doesn't exist (for display purposes)
        user_profile_obj = UserProfile.objects.create(user=request.user)
    except Exception as e:
        logger.error(f"Error loading user profile in edit_profile: {e}")
        user_profile_obj = None
    
    context = {
        'user': request.user,
        'is_business_owner': is_business_owner,
        'business': business,
        'user_profile': user_profile_obj
    }
    return render(request, 'auth/edit_profile.html', context)

@login_required
def edit_business_profile(request):
    """Edit business profile view for business owners"""
    # Get user's business
    business = None
    try:
        if hasattr(request.user, 'owned_businesses'):
            business = request.user.owned_businesses.first()
        else:
            business = Businesses.objects.filter(owner=request.user).first()
    except:
        pass
    
    if not business:
        return JsonResponse({
            'success': False,
            'message': 'No business found associated with your account.'
        }, status=400)
    
    if request.method == 'POST':
        try:
            # Handle FormData request for business
            if 'name' in request.POST:
                business.name = request.POST.get('name', '')
            if 'description' in request.POST:
                business.description = request.POST.get('description', '')
            if 'location' in request.POST:
                business.location = request.POST.get('location', '')
            if 'contact_email' in request.POST:
                business.contact_email = request.POST.get('contact_email', '')
            if 'contact_phone' in request.POST:
                business.contact_phone = request.POST.get('contact_phone', '')
            if 'website' in request.POST:
                business.website = request.POST.get('website', '')
            if 'business_type' in request.POST:
                business.business_type = request.POST.get('business_type', '')
            if 'established_date' in request.POST:
                date_str = request.POST.get('established_date', '')
                if date_str:
                    from datetime import datetime
                    try:
                        business.established_date = datetime.strptime(date_str, '%Y-%m-%d').date()
                    except (ValueError, TypeError):
                        pass
            
            # Handle logo upload
            if 'logo' in request.FILES:
                business.logo = request.FILES['logo']
            
            business.save()
            business.refresh_from_db()
            
            logger.info(f"Business profile updated for {business.name} by {request.user.username}")
            
            return JsonResponse({
                'success': True,
                'message': 'Business profile updated successfully!',
                'business': {
                    'id': business.id,
                    'name': business.name,
                    'description': business.description,
                    'location': business.location,
                    'contact_email': business.contact_email,
                    'contact_phone': business.contact_phone,
                    'website': business.website,
                    'business_type': business.business_type
                }
            })
            
        except Exception as e:
            logger.error(f"Business profile update error: {e}")
            return JsonResponse({
                'success': False,
                'message': f'Business profile update failed: {str(e)}'
            }, status=500)
    
    context = {
        'business': business,
        'is_business_owner': True
    }
    return render(request, 'auth/edit_business_profile.html', context)

@login_required
def business_dashboard(request):
    """Business dashboard view with analytics"""
    print("=== BUSINESS DASHBOARD VIEW CALLED ===")
    print(f"User: {request.user}")
    print(f"User authenticated: {request.user.is_authenticated}")
    try:
        # Get the user's business
        business = None
        try:
            business = request.user.owned_businesses.first()
        except:
            # If no business found, try to get from Business model
            from Business.models import Businesses
            business = Businesses.objects.filter(owner=request.user).first()
        
        if not business:
            print("NO BUSINESS FOUND - REDIRECTING TO ADD BUSINESS")
            messages.warning(request, "No business found associated with your account.")
            return redirect('add_business')
        
        print(f"Business found: {business.name}")
        
        # Get feedback statistics
        from Feedback.models import Feedbacks
        from django.db.models import Count, Avg, Q
        from datetime import datetime, timedelta
        from django.utils import timezone
        
        # Basic feedback counts (exclude spam for analytics)
        total_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False).count()
        spam_feedbacks = Feedbacks.objects.filter(business=business, is_spam=True).count()

        # Sentiment counts from stored labels
        positive_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False, sentiment='POS').count()
        negative_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False, sentiment='NEG').count()
        neutral_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False, sentiment='NEU').count()

        # Fallback: if sentiments are missing but ratings exist, infer counts by rating thresholds
        if (positive_feedbacks + negative_feedbacks + neutral_feedbacks) == 0 and total_feedbacks > 0:
            inferred_pos = Feedbacks.objects.filter(business=business, is_spam=False, rating__gte=4).count()
            inferred_neg = Feedbacks.objects.filter(business=business, is_spam=False, rating__lte=2).count()
            inferred_neu = total_feedbacks - inferred_pos - inferred_neg
            positive_feedbacks, negative_feedbacks, neutral_feedbacks = inferred_pos, inferred_neg, inferred_neu

        print(f"Dashboard counts for {business.name} -> total: {total_feedbacks}, pos: {positive_feedbacks}, neg: {negative_feedbacks}, neu: {neutral_feedbacks}, spam: {spam_feedbacks}")
        
        # Average rating
        avg_rating_result = Feedbacks.objects.filter(
            business=business, 
            is_spam=False
        ).aggregate(avg_rating=Avg('rating'))
        average_rating = avg_rating_result['avg_rating'] or 0.0
        
        # Rating distribution
        rating_stats = []
        for rating in range(1, 6):
            count = Feedbacks.objects.filter(
                business=business, 
                rating=rating, 
                is_spam=False
            ).count()
            rating_stats.append({
                'rating': rating,
                'count': count,
                'percentage': (count / total_feedbacks * 100) if total_feedbacks > 0 else 0
            })
        
        # Recent feedbacks (last 10, include both spam and non-spam for visibility)
        recent_feedbacks = Feedbacks.objects.filter(
            business=business
        ).order_by('-created_at')[:10]
        
        # Current month stats (last 30 days from today)
        monthly_stats = []
        current_date = timezone.now()
        
        # Get feedbacks from the last 30 days
        month_start = current_date - timedelta(days=30)
        month_feedbacks = Feedbacks.objects.filter(
            business=business,
            is_spam=False,
            created_at__gte=month_start,
            created_at__lte=current_date
        )
        
        monthly_stats.append({
            'month': current_date.strftime('%b %Y'),
            'total': month_feedbacks.count(),
            'positive': month_feedbacks.filter(sentiment='POS').count(),
            'negative': month_feedbacks.filter(sentiment='NEG').count(),
            'neutral': month_feedbacks.filter(sentiment='NEU').count(),
            'average_rating': float(month_feedbacks.aggregate(avg=Avg('rating'))['avg'] or 0.0)
        })
        
        # Sentiment data for charts
        sentiment_data = {
            'positive': positive_feedbacks,
            'negative': negative_feedbacks,
            'neutral': neutral_feedbacks,
            'spam': spam_feedbacks
        }
        
        # Check if AI summary needs to be generated or updated
        ai_summary = business.ai_summary
        summary_needs_update = False
        
        if not ai_summary or not business.summary_updated_at:
            summary_needs_update = True
        else:
            # Check if summary is older than 24 hours OR if new feedback has been added since last summary
            time_diff = timezone.now() - business.summary_updated_at
            
            # Check if new feedback has been added since last summary
            new_feedback_count = Feedbacks.objects.filter(
                business=business,
                created_at__gt=business.summary_updated_at,
                is_spam=False
            ).count()
            
            if time_diff.total_seconds() > 24 * 3600 or new_feedback_count > 0:  # 24 hours OR new feedback
                summary_needs_update = True
        
        context = {
            'business': business,
            'total_feedbacks': total_feedbacks,
            'positive_feedbacks': positive_feedbacks,
            'negative_feedbacks': negative_feedbacks,
            'neutral_feedbacks': neutral_feedbacks,
            'spam_feedbacks': spam_feedbacks,
            'average_rating': round(float(average_rating), 1),
            'sentiment_data': sentiment_data,
            'rating_stats': rating_stats,
            'recent_feedbacks': recent_feedbacks,
            'monthly_stats': monthly_stats,
            'ai_summary': ai_summary,
            'summary_needs_update': summary_needs_update,
            'summary_updated_at': business.summary_updated_at
        }
        
        print("RENDERING BUSINESS DASHBOARD TEMPLATE")
        return render(request, 'auth/business_dashboard.html', context)
        
    except Exception as e:
        logger.error(f"Error in business_dashboard: {e}")
        messages.error(request, "An error occurred while loading your dashboard.")
        return redirect('home')

@login_required
@require_http_methods(["POST"])
def generate_ai_summary(request):
    """Generate AI summary for business feedbacks"""
    try:
        from django.utils import timezone
        
        logger.info(f"AI summary generation requested by user: {request.user.username}")
        
        # Get the user's business
        business = None
        try:
            business = request.user.owned_businesses.first()
            logger.info(f"Found business via owned_businesses: {business}")
        except Exception as e:
            logger.info(f"Error getting business via owned_businesses: {e}")
            business = Businesses.objects.filter(owner=request.user).first()
            logger.info(f"Found business via direct query: {business}")
        
        if not business:
            logger.error(f"No business found for user: {request.user.username}")
            return JsonResponse({
                'success': False,
                'message': 'No business found associated with your account.'
            }, status=400)
        
        # Import AI summary service
        from AI.services.summary import generate_current_week_summary
        
        logger.info(f"Generating summary for business: {business.name} (ID: {business.id})")
        
        # Generate current week AI summary
        summary = generate_current_week_summary(
            business_id=business.id,
            business_name=business.name,
            business_type=business.business_type
        )
        
        logger.info(f"Generated summary length: {len(summary) if summary else 0}")
        
        # Update business with new summary
        business.ai_summary = summary
        business.summary_updated_at = timezone.now()
        business.save()
        
        # Check if this is a fallback summary (contains "AI analysis temporarily unavailable")
        is_fallback = "AI analysis temporarily unavailable" in summary or "AI service is currently at capacity" in summary
        
        logger.info(f"Summary generation completed. Is fallback: {is_fallback}")
        
        return JsonResponse({
            'success': True,
            'message': 'Summary generated successfully!' + (' (Basic summary - AI service temporarily unavailable)' if is_fallback else ''),
            'summary': summary,
            'updated_at': business.summary_updated_at.strftime('%Y-%m-%d %H:%M:%S'),
            'is_fallback': is_fallback
        })
        
    except Exception as e:
        logger.error(f"Error generating AI summary: {e}")
        return JsonResponse({
            'success': False,
            'message': f'Error generating AI summary: {str(e)}'
        }, status=500)

@login_required
def business_feedbacks(request):
    """Business feedbacks management view"""
    if not request.user.owned_businesses.exists():
        messages.error(request, 'You do not have a business account.')
        return redirect('user_profile')
    
    business = request.user.owned_businesses.first()
    
    # Get all feedbacks with filtering
    from Feedback.models import Feedbacks
    feedbacks = Feedbacks.objects.filter(business=business)
    
    # Apply filters
    sentiment_filter = request.GET.get('sentiment')
    rating_filter = request.GET.get('rating')
    spam_filter = request.GET.get('spam')
    
    if sentiment_filter:
        feedbacks = feedbacks.filter(sentiment=sentiment_filter)
    if rating_filter:
        feedbacks = feedbacks.filter(rating=rating_filter)
    if spam_filter == 'true':
        feedbacks = feedbacks.filter(is_spam=True)
    elif spam_filter == 'false':
        feedbacks = feedbacks.filter(is_spam=False)
    
    feedbacks = feedbacks.order_by('-created_at')

    # Aggregate counts consistent with dashboard (non-spam sentiment counts + spam count)
    total_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False).count()
    spam_feedbacks = Feedbacks.objects.filter(business=business, is_spam=True).count()
    positive_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False, sentiment='POS').count()
    negative_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False, sentiment='NEG').count()
    neutral_feedbacks = Feedbacks.objects.filter(business=business, is_spam=False, sentiment='NEU').count()
    
    context = {
        'business': business,
        'feedbacks': feedbacks,
        'sentiment_filter': sentiment_filter,
        'rating_filter': rating_filter,
        'spam_filter': spam_filter,
        'total_feedbacks': total_feedbacks,
        'spam_feedbacks': spam_feedbacks,
        'positive_feedbacks': positive_feedbacks,
        'negative_feedbacks': negative_feedbacks,
        'neutral_feedbacks': neutral_feedbacks,
    }
    
    return render(request, 'auth/business_feedbacks.html', context)

# OTP verification functions removed - direct registration now implemented
