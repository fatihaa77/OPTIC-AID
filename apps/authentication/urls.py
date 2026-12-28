from django.urls import path
from .views import *

app_name = 'authentication'
urlpatterns = [
    path('login', loginPage, name='login'),
    path('register', signUpPage, name='register'),
    path('logout', logoutView, name='logout'),
]