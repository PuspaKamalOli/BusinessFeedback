# Users/admin.py
from django.contrib import admin
from .models import Users

@admin.register(Users)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'profession', 'address', 'phone_number', 'is_active', 'is_verified', 'date_joined')
    list_filter = ('is_active', 'is_verified', 'profession')
    search_fields = ('username', 'email', 'address', 'phone_number')
    ordering = ('-date_joined',)
    readonly_fields = ('date_joined',)
    list_per_page = 25

    actions = ['mark_as_verified', 'mark_as_unverified']

    def mark_as_verified(self, request, queryset):
        queryset.update(is_verified=True)
        self.message_user(request, "Selected users have been marked as verified.")
    mark_as_verified.short_description = "Mark selected users as verified"

    def mark_as_unverified(self, request, queryset):
        queryset.update(is_verified=False)
        self.message_user(request, "Selected users have been marked as unverified.")
    mark_as_unverified.short_description = "Mark selected users as unverified"
