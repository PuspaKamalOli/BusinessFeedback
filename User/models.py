from django.db import models
from django.utils import timezone
from datetime import timedelta
import random
import string
from BusinessFeedback.file_utils import get_upload_path, validate_avatar_file

def user_profile_upload_path(instance, filename):
    """Upload path for user profile pictures"""
    return get_upload_path(instance, filename, 'profile_pics/')

class OTPVerification(models.Model):
    """Model to store OTP verification codes"""
    email = models.EmailField()
    otp_code = models.CharField(max_length=6)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    def save(self, *args, **kwargs):
        if not self.otp_code:
            self.otp_code = self.generate_otp()
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(minutes=10)  # OTP expires in 10 minutes
        super().save(*args, **kwargs)
    
    def generate_otp(self):
        """Generate a 6-digit OTP"""
        return ''.join(random.choices(string.digits, k=6))
    
    def is_expired(self):
        """Check if OTP has expired"""
        return timezone.now() > self.expires_at
    
    def __str__(self):
        return f"{self.email} - {self.otp_code}"

# UserProfile model to extend Django's default User model with additional fields
class UserProfile(models.Model):
    """Extended profile information for users"""
    user = models.OneToOneField(
        'auth.User', 
        on_delete=models.CASCADE, 
        related_name='userprofile'
    )
    phone_number = models.CharField(max_length=17, blank=True, null=True)
    profession = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True, max_length=500)
    date_of_birth = models.DateField(blank=True, null=True)
    profile_picture = models.ImageField(
        upload_to=user_profile_upload_path,
        blank=True, 
        null=True,
        validators=[validate_avatar_file]
    )
    email_notifications = models.BooleanField(default=True)
    sms_notifications = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    @property
    def phone(self):
        return self.phone_number
    
    @property
    def get_profession(self):
        return self.profession or ''

# Keep the old Users model for backward compatibility
class Users(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    profession = models.CharField(max_length=100)
    address= models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    date_joined = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    profile_picture = models.ImageField(
        upload_to=user_profile_upload_path,
        blank=True, 
        null=True,
        validators=[validate_avatar_file]
    )
    bio = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.username
