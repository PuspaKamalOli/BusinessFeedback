from django.urls import path
from . import views
urlpatterns = [ 
    path('user/', views.user_list, name='user_list'),
    path('user/<int:pk>/', views.user_detail, name='user_detail'),
    path('user/<int:pk>/feedbacks/', views.user_feedbacks, name='user_feedbacks'),
    path('user/rankings/', views.user_rankings, name='user_rankings'),
]