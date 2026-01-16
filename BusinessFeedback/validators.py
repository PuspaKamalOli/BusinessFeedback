"""
Custom validators for BusinessFeedback application
"""
import re
import logging
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

logger = logging.getLogger('BusinessFeedback')

def validate_gmail_email(value):
    """Validate that email is a Gmail address"""
    if not value:
        raise ValidationError(_('Email is required.'))
    
    # Check if it's a valid email format
    email_regex = re.compile(r'^[a-zA-Z0-9._%+-]+@gmail\.com$')
    if not email_regex.match(value):
        raise ValidationError(_('Please provide a valid Gmail address (e.g., user@gmail.com).'))
    
    return value

def validate_phone_number(value):
    """Validate phone number format"""
    if not value:
        return value  # Allow empty phone numbers
    
    # Remove all non-digit characters
    digits_only = re.sub(r'\D', '', value)
    
    # Check if it's a valid length (7-15 digits)
    if len(digits_only) < 7 or len(digits_only) > 15:
        raise ValidationError(_('Please enter a valid phone number (7-15 digits).'))
    
    return value

def validate_business_name(value):
    """Validate business name"""
    if not value:
        raise ValidationError(_('Business name is required.'))
    
    if len(value.strip()) < 2:
        raise ValidationError(_('Business name must be at least 2 characters long.'))
    
    if len(value) > 100:
        raise ValidationError(_('Business name must be less than 100 characters.'))
    
    # Check for potentially harmful characters
    if re.search(r'[<>"\']', value):
        raise ValidationError(_('Business name contains invalid characters.'))
    
    return value.strip()

def validate_comment_text(value):
    """Validate comment/feedback text"""
    if not value:
        raise ValidationError(_('Comment is required.'))
    
    if len(value.strip()) < 10:
        raise ValidationError(_('Comment must be at least 10 characters long.'))
    
    if len(value) > 2000:
        raise ValidationError(_('Comment must be less than 2000 characters.'))
    
    # Check for excessive whitespace
    if len(value.strip()) != len(value.replace('\n', '').replace('\t', '').strip()):
        # Allow some whitespace but not excessive
        pass
    
    return value.strip()

def validate_rating(value):
    """Validate rating value"""
    try:
        rating = float(value)
        if rating < 0 or rating > 5:
            raise ValidationError(_('Rating must be between 0 and 5.'))
        return rating
    except (ValueError, TypeError):
        raise ValidationError(_('Rating must be a valid number.'))

def validate_username(value):
    """Validate username"""
    if not value:
        raise ValidationError(_('Username is required.'))
    
    if len(value) < 3:
        raise ValidationError(_('Username must be at least 3 characters long.'))
    
    if len(value) > 30:
        raise ValidationError(_('Username must be less than 30 characters.'))
    
    # Check for valid characters (alphanumeric and underscore only)
    if not re.match(r'^[a-zA-Z0-9_]+$', value):
        raise ValidationError(_('Username can only contain letters, numbers, and underscores.'))
    
    # Check if it starts with a letter
    if not value[0].isalpha():
        raise ValidationError(_('Username must start with a letter.'))
    
    return value.lower()

def validate_password_strength(value):
    """Validate password strength"""
    if not value:
        raise ValidationError(_('Password is required.'))
    
    if len(value) < 8:
        raise ValidationError(_('Password must be at least 8 characters long.'))
    
    if len(value) > 128:
        raise ValidationError(_('Password must be less than 128 characters.'))
    
    # Check for at least one uppercase letter
    if not re.search(r'[A-Z]', value):
        raise ValidationError(_('Password must contain at least one uppercase letter.'))
    
    # Check for at least one lowercase letter
    if not re.search(r'[a-z]', value):
        raise ValidationError(_('Password must contain at least one lowercase letter.'))
    
    # Check for at least one digit
    if not re.search(r'\d', value):
        raise ValidationError(_('Password must contain at least one number.'))
    
    return value

def sanitize_input(value):
    """Sanitize user input to prevent XSS"""
    if not value:
        return value
    
    # Remove potentially dangerous HTML tags
    dangerous_tags = ['script', 'iframe', 'object', 'embed', 'form', 'input']
    for tag in dangerous_tags:
        value = re.sub(f'<{tag}[^>]*>.*?</{tag}>', '', value, flags=re.IGNORECASE | re.DOTALL)
        value = re.sub(f'<{tag}[^>]*/?>', '', value, flags=re.IGNORECASE)
    
    # Remove javascript: and data: protocols
    value = re.sub(r'javascript:', '', value, flags=re.IGNORECASE)
    value = re.sub(r'data:', '', value, flags=re.IGNORECASE)
    
    return value.strip()
