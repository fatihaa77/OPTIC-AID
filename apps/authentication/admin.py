from django.contrib import admin

from apps.authentication.models import User


class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'email', 'role', 'last_login', 'is_staff')

# Register your models here.
admin.site.register(User, UserAdmin)