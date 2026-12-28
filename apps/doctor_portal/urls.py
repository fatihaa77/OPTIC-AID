from django.urls import path
from .views import *

app_name = 'doctor_portal'
urlpatterns = [
    path('doctor/dashboard', dashboard, name='doctor_dashboard'),
    path('doctor/dashboard/change-appointment/<int:appointment_id>/<str:action>/', changeAppointment, name='change_appointment'),
]