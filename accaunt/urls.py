from django.urls import path
from .views import *

urlpatterns = [
    path('register/',register,name='register'),
    path('login/',login_user,name='login'),
    path('logout/',logout_user,name='logout'),
    path('change-password/',change_password,name='change_password'),
    path('profile/',profile,name='profile'),
]