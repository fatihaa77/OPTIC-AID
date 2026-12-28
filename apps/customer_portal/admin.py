from django.contrib import admin
from apps.customer_portal.models import Records, Report, Appointment

# Register your models here.
class RecordsAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'eye_type', 'prediction', 'created_at')

class ReportsAdmin(admin.ModelAdmin):
    list_display = ('records__id', 'report', 'created_at')

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('user__first_name', 'doctor__first_name', 'datetime', 'approved_status')

# Register your models here.
admin.site.register(Records, RecordsAdmin)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Report, ReportsAdmin)
