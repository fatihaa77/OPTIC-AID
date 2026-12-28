from django.db import models
from django.contrib.auth.models import User, AbstractUser


# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ('Customer', 'Customer'),
        ('Doctor', 'Doctor'),
        ('Administrator', 'Administrator'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Administrator')
    AVAILABILITY_CHOICES = (
        ('available', 'available'),
        ('unavailable', 'unavailable'),
    )
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='available')
    experience = models.PositiveIntegerField(default=0, null=True, blank=True)
    occupation = models.CharField(max_length=100, null=True, blank=True)
