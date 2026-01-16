from django.urls import path
from . import auth_views

urlpatterns = [
    # Authentication URLs
    path('user-register/', auth_views.user_register, name='user_register'),
    path('user-login/', auth_views.user_login, name='user_login'),
    path('business-register/', auth_views.business_register, name='business_register'),
    path('logout/', auth_views.user_logout, name='user_logout'),
    
    # OTP verification removed - direct registration now
    
    # Profile URLs
    path('profile/', auth_views.user_profile, name='user_profile'),
    path('edit-profile/', auth_views.edit_profile, name='edit_profile'),
    path('edit-business-profile/', auth_views.edit_business_profile, name='edit_business_profile'),
    
    # Business URLs
    path('business-dashboard/', auth_views.business_dashboard, name='business_dashboard'),
    path('business-feedbacks/', auth_views.business_feedbacks, name='business_feedbacks'),
    path('generate-ai-summary/', auth_views.generate_ai_summary, name='generate_ai_summary'),
]
