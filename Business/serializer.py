from rest_framework import serializers
from .models import Businesses

class BusinessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Businesses
        fields = ['id', 'name', 'description', 'location', 'contact_email', 'contact_phone', 'website', 'logo', 'established_date', 'is_active', 'rating', 'reviews_count', 'business_type']