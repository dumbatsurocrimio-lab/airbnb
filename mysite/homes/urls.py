from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name='home'),
    
    path('home/<int:pk>/', views.home_detail, name='home_detail'),
]