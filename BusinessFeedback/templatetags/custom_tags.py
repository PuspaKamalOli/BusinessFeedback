from django import template
from Business.models import Businesses

register = template.Library()

@register.filter
def has_business(user):
    """Check if user owns a business"""
    if not user or not user.is_authenticated:
        return False
    
    try:
        # Check if user has owned_businesses relationship
        if hasattr(user, 'owned_businesses'):
            return user.owned_businesses.exists()
        
        # Fallback: check Business model directly
        return Businesses.objects.filter(owner=user).exists()
    except:
        return False
