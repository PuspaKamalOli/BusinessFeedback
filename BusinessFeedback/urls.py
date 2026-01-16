"""
URL configuration for BusinessFeedback project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import health_views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('AI/', include('AI.urls')),
    path('Business/', include('Business.urls')),
    path('Feedback/', include('Feedback.urls')),
    path('User/', include('User.urls')),
    
    # Authentication routes
    path('auth/', include('User.auth_urls')),
    
    # Frontend routes
    path('', views.home, name='home'),
    path('businesses/', views.businesses, name='businesses'),
    path('browse-businesses/', views.browse_businesses, name='browse_businesses'),
    path('business-profile/<int:business_id>/', views.business_profile, name='business_profile'),
    path('user-profile/<int:user_id>/', views.user_profile_public, name='user_profile_public'),
    path('users/', views.users, name='users'),
    path('add-feedback/', views.add_feedback, name='add_feedback'),
    path('add-business/', views.add_business, name='add_business'),
    path('rankings/', views.rankings, name='rankings'),
    
    # API endpoints for frontend
    path('api/submit-feedback/', views.submit_feedback, name='submit_feedback'),
    path('api/submit-business/', views.submit_business, name='submit_business'),
    path('api/businesses/', views.get_businesses_api, name='get_businesses_api'),
    path('api/users/', views.get_users_api, name='get_users_api'),
    path('api/feedbacks/', views.get_feedbacks_api, name='get_feedbacks_api'),
    path('api/rankings/', views.get_rankings_api, name='get_rankings_api'),
    
    # Health check endpoints
    path('health/', health_views.health_check, name='health_check'),
    path('health/detailed/', health_views.detailed_health_check, name='detailed_health_check'),
    path('health/ready/', health_views.readiness_check, name='readiness_check'),
    path('health/live/', health_views.liveness_check, name='liveness_check'),
    
    # Fix business owners endpoint
    path('fix-business-owners/', views.fix_business_owners, name='fix_business_owners'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
