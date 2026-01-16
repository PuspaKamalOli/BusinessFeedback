from django.urls import path
from . import views
urlpatterns = [
    path('feedback/', views.feedback_list, name='feedback_list'),
    path('feedback/<int:pk>/', views.feedback_detail, name='feedback_detail'),
    path('user/<int:user_id>/feedbacks/', views.user_feedbacks, name='user_feedbacks'),
]