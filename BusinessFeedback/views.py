from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import DatabaseError, IntegrityError, connection
from django.core.cache import cache
import json
import requests
import logging
import time
from django.conf import settings

# Configure logger
logger = logging.getLogger('BusinessFeedback')

def home(request):
    """Home page view"""
    context = {}
    
    # If user is authenticated, get their Users record ID for feedback filtering
    if request.user.is_authenticated:
        try:
            from User.models import Users
            from Business.models import Businesses
            
            # Get or create Users record
            try:
                users_record = Users.objects.get(username=request.user.username)
                context['users_record_id'] = users_record.id
            except Users.DoesNotExist:
                # If no Users record exists, create one
                users_record = Users.objects.create(
                    username=request.user.username,
                    email=request.user.email,
                    profession='User',
                    address='Not specified',
                    phone_number='',
                    is_active=True,
                    is_verified=True
                )
                context['users_record_id'] = users_record.id
                logger.info(f"Created new Users record for {request.user.username}")
            
            # Check if user is a business owner
            try:
                if hasattr(request.user, 'owned_businesses'):
                    user_business = request.user.owned_businesses.first()
                else:
                    user_business = Businesses.objects.filter(owner=request.user).first()
                
                if user_business:
                    context['user_business_id'] = user_business.id
                    context['is_business_owner'] = True
                else:
                    context['is_business_owner'] = False
            except Exception as e:
                logger.warning(f"Could not check business ownership for {request.user.username}: {e}")
                context['is_business_owner'] = False
                
        except (DatabaseError, IntegrityError) as e:
            logger.error(f"Failed to create Users record for {request.user.username}: {e}")
            messages.error(request, "Unable to set up user profile. Please try again.")
        except DatabaseError as e:
            logger.error(f"Database error in home view: {e}")
            messages.error(request, "Database connection issue. Please try again later.")
        except Exception as e:
            logger.error(f"Unexpected error in home view: {e}")
            messages.error(request, "An unexpected error occurred. Please try again.")
    
    return render(request, 'home.html', context)


@login_required
def businesses(request):
    """Businesses listing page - requires authentication"""
    return render(request, 'businesses.html')

@login_required
def browse_businesses(request):
    """Browse businesses page for users to find businesses to comment on"""
    return render(request, 'browse_businesses.html')

@login_required
def business_profile(request, business_id):
    """Business profile page showing business details and all feedbacks"""
    return render(request, 'business_profile.html', {'business_id': business_id})

@login_required
def user_profile_public(request, user_id):
    """Public user profile page showing user details and their feedbacks"""
    return render(request, 'user_profile_public.html', {'user_id': user_id})

@login_required
def users(request):
    """Users listing page - requires authentication"""
    return render(request, 'users.html')

@login_required
def add_feedback(request):
    """Add feedback form page - requires authentication"""
    return render(request, 'add_feedback.html')

@login_required
def add_business(request):
    """Add business form page - requires authentication"""
    return render(request, 'add_business.html')

@login_required
def rankings(request):
    """Rankings and analytics page - requires authentication"""
    return render(request, 'rankings.html')

@csrf_exempt
@require_http_methods(["POST"])
def submit_feedback(request):
    """Handle feedback form submission"""
    try:
        data = json.loads(request.body)
        
        # If user is authenticated, we need to get or create a Users record
        if request.user.is_authenticated:
            from User.models import Users
            from django.contrib.auth.models import User
            
            # Get or create a Users record for the authenticated user
            users_record, created = Users.objects.get_or_create(
                username=request.user.username,
                defaults={
                    'email': request.user.email,
                    'profession': 'User',
                    'address': 'Not specified',
                    'phone_number': '',
                    'is_active': True,
                    'is_verified': True
                }
            )
            
            # Update the data to use the Users record ID
            data['user'] = users_record.id
        
        # Make API call to create feedback
        response = requests.post(
            f"{request.scheme}://{request.get_host()}/Feedback/feedback/",
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 201:
            return JsonResponse({
                'success': True,
                'message': 'Feedback submitted successfully!',
                'data': response.json()
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Failed to submit feedback',
                'errors': response.json()
            }, status=400)
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'Error: {str(e)}'
        }, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def submit_business(request):
    """Handle business form submission"""
    try:
        data = json.loads(request.body)
        
        # Make API call to create business
        response = requests.post(
            f"{request.scheme}://{request.get_host()}/Business/business/",
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 201:
            return JsonResponse({
                'success': True,
                'message': 'Business added successfully!',
                'data': response.json()
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Failed to add business',
                'errors': response.json()
            }, status=400)
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'Error: {str(e)}'
        }, status=500)

def get_businesses_api(request):
    """API endpoint for businesses data"""
    try:
        from Business.views import business_list
        
        # Call the business_list view directly
        response = business_list(request)
        
        # Convert DRF Response to Django JsonResponse
        if hasattr(response, 'data'):
            return JsonResponse(response.data, safe=False)
        else:
            logger.error("Invalid response from business_list view")
            return JsonResponse({'error': 'Invalid response from server'}, status=500)
        
    except DatabaseError as e:
        logger.error(f"Database error in get_businesses_api: {e}")
        return JsonResponse({'error': 'Database connection issue. Please try again later.'}, status=503)
    except Exception as e:
        logger.error(f"Unexpected error in get_businesses_api: {e}")
        return JsonResponse({'error': 'An unexpected error occurred. Please try again.'}, status=500)

def get_users_api(request):
    """API endpoint for users data"""
    try:
        from User.views import user_list
        from rest_framework.response import Response
        
        # Call the user_list view directly
        response = user_list(request)
        
        # Convert DRF Response to Django JsonResponse
        if hasattr(response, 'data'):
            return JsonResponse(response.data, safe=False)
        else:
            return JsonResponse({'error': 'Invalid response'}, status=500)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_feedbacks_api(request):
    """API endpoint for feedbacks data"""
    try:
        from Feedback.views import feedback_list
        
        # Call the feedback_list view directly
        response = feedback_list(request)
        
        # Convert DRF Response to Django JsonResponse
        if hasattr(response, 'data'):
            return JsonResponse(response.data, safe=False)
        else:
            return JsonResponse({'error': 'Invalid response'}, status=500)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_rankings_api(request):
    """API endpoint for rankings data"""
    try:
        from Business.views import business_rankings
        
        # Call the business_rankings view directly
        response = business_rankings(request)
        
        # Convert DRF Response to Django JsonResponse
        if hasattr(response, 'data'):
            return JsonResponse(response.data, safe=False)
        else:
            logger.error("Invalid response from business_rankings view")
            return JsonResponse({'error': 'Invalid response from server'}, status=500)
        
    except DatabaseError as e:
        logger.error(f"Database error in get_rankings_api: {e}")
        return JsonResponse({'error': 'Database connection issue. Please try again later.'}, status=503)
    except Exception as e:
        logger.error(f"Unexpected error in get_rankings_api: {e}")
        return JsonResponse({'error': 'An unexpected error occurred. Please try again.'}, status=500)

def health_check(request):
    """Health check endpoint for monitoring"""
    start_time = time.time()
    health_status = {
        'status': 'healthy',
        'timestamp': time.time(),
        'version': '1.0.0',
        'services': {}
    }
    
    # Check database connection
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        health_status['services']['database'] = 'healthy'
    except Exception as e:
        health_status['services']['database'] = f'unhealthy: {str(e)}'
        health_status['status'] = 'degraded'
        logger.error(f"Database health check failed: {e}")
    
    # Check cache
    try:
        cache.set('health_check', 'ok', 10)
        cache_result = cache.get('health_check')
        if cache_result == 'ok':
            health_status['services']['cache'] = 'healthy'
        else:
            health_status['services']['cache'] = 'unhealthy'
            health_status['status'] = 'degraded'
    except Exception as e:
        health_status['services']['cache'] = f'unhealthy: {str(e)}'
        health_status['status'] = 'degraded'
        logger.error(f"Cache health check failed: {e}")
    
    # Calculate response time
    response_time = time.time() - start_time
    health_status['response_time'] = round(response_time * 1000, 2)  # in milliseconds
    
    # Return appropriate status code
    status_code = 200 if health_status['status'] == 'healthy' else 503
    
    return JsonResponse(health_status, status=status_code)

def fix_business_owners(request):
    """Fix businesses that don't have owners set"""
    try:
        from Business.models import Businesses
        from django.contrib.auth.models import User
        
        # Find businesses without owners
        businesses_without_owners = Businesses.objects.filter(owner__isnull=True)
        
        fixed_count = 0
        for business in businesses_without_owners:
            try:
                # Try to find a user with the same email as the business contact email
                user = User.objects.get(email=business.contact_email)
                business.owner = user
                business.save()
                fixed_count += 1
                logger.info(f'Fixed: {business.name} -> {user.username}')
            except User.DoesNotExist:
                logger.warning(f'No user found for business: {business.name} (email: {business.contact_email})')
            except Exception as e:
                logger.error(f'Error fixing {business.name}: {e}')
        
        return JsonResponse({
            'success': True,
            'message': f'Successfully fixed {fixed_count} businesses',
            'fixed_count': fixed_count,
            'total_without_owners': businesses_without_owners.count()
        })
        
    except Exception as e:
        logger.error(f"Error in fix_business_owners: {e}")
        return JsonResponse({
            'success': False,
            'message': f'Error fixing business owners: {str(e)}'
        }, status=500)
