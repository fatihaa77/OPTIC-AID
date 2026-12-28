from django.urls import path
from .views import *

app_name = 'customer_portal'
urlpatterns = [
    path('customer/dashboard', dashboard, name='customer_dashboard'),
    path('customer/dashboard/detect', detect, name='detect_customer'),
    path('customer/dashboard/appointment', appointment, name='make_appointment'),
    path('customer/dashboard/generate-report/<int:pk>', generate_report, name='generate_report'),
]