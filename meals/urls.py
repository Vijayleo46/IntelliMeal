from django.urls import path
from . import views

urlpatterns = [
    # Frontend
    path('', views.index, name='index'),
    
    # API endpoints
    path('api/meal/upload/', views.upload_meal, name='upload_meal'),
    path('api/meal/<int:meal_id>/confirm/', views.confirm_meal, name='confirm_meal'),
    path('api/user/daily-summary/', views.daily_summary, name='daily_summary'),
    path('api/food/search/', views.search_food, name='search_food'),
]

