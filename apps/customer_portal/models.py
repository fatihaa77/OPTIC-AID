from django.db import models
from apps.authentication.models import User
from apps.customer_portal.utils.upload_paths import eye_image_upload_path, report_upload_path

# Create your models here.
class Records(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    eye_type = models.CharField(max_length=10)
    eye_image = models.FileField(upload_to=eye_image_upload_path)
    prediction = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.prediction


class Report(models.Model):
    records = models.ForeignKey(Records, on_delete=models.CASCADE, related_name='records_reports')
    report = models.FileField(upload_to=report_upload_path)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.report.name

class Appointment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_appointments')
    datetime = models.DateTimeField()
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_appointments')
    APPOINTMENT_STATUS = (
        ('Accepted', 'Accepted'),
        ('OnHold', 'OnHold'),
        ('Rejected', 'Rejected'),
    )
    record = models.ForeignKey(Records, on_delete=models.CASCADE, related_name='records_appointments', null=True, blank=True)
    approved_status = models.CharField(max_length=20, choices=APPOINTMENT_STATUS, default='OnHold')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.doctor)