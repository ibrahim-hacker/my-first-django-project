from django.urls import path

from myapp import views # Import the home view from views.py

urlpatterns = [

path('', views.home, name='home'),
path('courses/', views.course, name='course'),
path('register/', views.register, name='register'),
]
