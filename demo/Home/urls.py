from django.urls import re_path

from . import views

urlpatterns = [
    re_path(r'^/$', views.landing),
    re_path(r'^home/$', views.Home, name='home'),
    re_path('login/', views.user_login, name='login'),
    re_path('register/', views.user_register, name='register'),
    re_path('dashboard/', views.dashboard, name='dashboard'),
    re_path(r'^gifter/', views.Gifter, name='gifter'),
    re_path(r'^my_challenge/', views.My_Challenge, name='my_challenge'),
    re_path(r'^my_profile/', views.My_Profile, name='my_profile'),
]
