from django.urls import path
from . import views
urlpatterns = [
    path('business/', views.business_list, name='business_list'),
    path('business/<int:pk>/', views.business_detail, name='business_detail'),
    path('business/<int:pk>/feedbacks/', views.business_feedbacks, name='business_feedbacks'),
    path('business/rankings/', views.business_rankings, name='business_rankings'),
    path('business/rankings/categories/', views.business_category_rankings, name='business_category_rankings'),
]