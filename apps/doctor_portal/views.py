from datetime import datetime
from django.contrib import messages

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from apps.customer_portal.models import Appointment

@login_required(login_url='authentication:login')
def dashboard(request):
    initials = ''.join([name[0].upper() for name in request.user.first_name.replace("Dr. ", "").split()])
    requested_appointments = Appointment.objects.filter(doctor=request.user, approved_status="OnHold", datetime__gt=datetime.now())
    upcoming_appointments = Appointment.objects.filter(doctor=request.user, approved_status="Accepted", datetime__gt=datetime.now())
    return render(request, 'DoctorDashboard.html', context={'initials': initials,
                                                            'requested_appointments': requested_appointments,
                                                            'upcoming_appointments': upcoming_appointments,})

@login_required(login_url='authentication:login')
def changeAppointment(request, appointment_id, action):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.approved_status = action
    appointment.save()
    messages.success(request, f"Appointment Status updated")
    return redirect('doctor_portal:doctor_dashboard')