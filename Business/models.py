
from django.db import models
from django.contrib.auth.models import User
from BusinessFeedback.file_utils import get_upload_path, validate_image_file

def business_logo_upload_path(instance, filename):
    """Upload path for business logos"""
    return get_upload_path(instance, filename, 'logos/')

class Businesses(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    website = models.URLField(blank=True, null=True)
    logo = models.ImageField(
        upload_to=business_logo_upload_path,
        blank=True, 
        null=True,
        validators=[validate_image_file]
    )
    established_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    reviews_count = models.IntegerField(default=0)
    business_type = models.CharField(max_length=50, choices=[
        ('TECH', 'Technology'),
        ('FOOD', 'Food & Beverage'),
        ('HEALTH', 'Healthcare'),
        ('EDU', 'Education'),
        ('FIN', 'Finance'),
        ('RETAIL', 'Retail'),
        ('CONS', 'Consulting'),
        ('ENT', 'Entertainment'),
    ])
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='owned_businesses')
    ai_summary = models.TextField(blank=True, null=True, help_text="AI-generated summary of recent feedbacks")
    summary_updated_at = models.DateTimeField(null=True, blank=True, help_text="When the AI summary was last updated")

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'business_business'  # Ensure consistency