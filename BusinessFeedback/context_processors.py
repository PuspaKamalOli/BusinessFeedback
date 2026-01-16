from Business.models import Businesses

def user_business_context(request):
    """Add user business information to template context"""
    context = {}
    
    if request.user.is_authenticated:
        try:
            # Check if user has owned_businesses relationship
            if hasattr(request.user, 'owned_businesses'):
                context['user_has_business'] = request.user.owned_businesses.exists()
            else:
                # Fallback: check Business model directly
                context['user_has_business'] = Businesses.objects.filter(owner=request.user).exists()
        except:
            context['user_has_business'] = False
    else:
        context['user_has_business'] = False
    
    return context
