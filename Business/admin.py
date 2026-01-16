# Business/admin.py
from django.contrib import admin
from .models import Businesses

@admin.register(Businesses)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ('name', 'business_type', 'location', 'contact_email', 'contact_phone', 'rating', 'reviews_count', 'is_active')
    list_filter = ('business_type', 'is_active', 'location')
    search_fields = ('name', 'contact_email', 'location', 'description')
    ordering = ('-rating', 'name')
    readonly_fields = ('established_date', 'rating', 'reviews_count')
    list_per_page = 25

    actions = ['activate_business', 'deactivate_business']

    def activate_business(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, "Selected businesses have been activated.")
    activate_business.short_description = "Activate selected businesses"

    def deactivate_business(self, request, queryset):
        queryset.update(is_active=False)
        self.message_user(request, "Selected businesses have been deactivated.")
    deactivate_business.short_description = "Deactivate selected businesses"