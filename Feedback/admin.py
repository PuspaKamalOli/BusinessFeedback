from django.contrib import admin
from .models import Feedbacks
from decimal import Decimal
from django.contrib.admin import SimpleListFilter

class BusinessFilter(SimpleListFilter):
    title = 'Business'
    parameter_name = 'business'

    def lookups(self, request, model_admin):
        businesses = set(Feedbacks.objects.values_list('business__name', 'business__id'))
        return [(str(bid), bname) for bname, bid in businesses]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(business__id=self.value())
        return queryset

@admin.register(Feedbacks)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'business', 'get_rating', 'short_comment', 'sentiment', 'is_spam', 'is_blocked', 'created_at')
    list_filter = (BusinessFilter, 'sentiment', 'is_spam', 'is_blocked', 'created_at', 'rating')
    search_fields = ('user__username', 'business__name', 'comment')
    list_editable = ('is_blocked',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'sentiment', 'is_spam', 'is_blocked')
    list_per_page = 50  # Limit rows per page for readability

    fieldsets = (
        (None, {
            'fields': ('user', 'business', 'comment', 'rating')
        }),
        ('Analysis', {
            'fields': ('sentiment', 'is_spam', 'is_blocked')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )

    def get_rating(self, obj):
        try:
            return f"{Decimal(str(obj.rating)):.1f}"
        except Exception as e:
            return f"Error: {e}"
    get_rating.short_description = 'Rating'

    def short_comment(self, obj):
        max_length = 50  # Limit comment length in changelist
        return obj.comment[:max_length] + ('...' if len(obj.comment) > max_length else '')
    short_comment.short_description = 'Comment'