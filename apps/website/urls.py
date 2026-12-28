from django.urls import path
from .views import *

app_name = 'website'
urlpatterns = [
    path('', homePage, name='home'),
    path('services', servicesPage, name='services'),
    path('contact', contactUsPage, name='contact'),

]