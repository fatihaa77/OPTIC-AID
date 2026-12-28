from django.contrib import admin
from apps.website.models import ContactUs, DiseaseCausesAndTreatment

# Register your models here.
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'gender', 'email', 'phone', 'message', 'created_at')

class DiseaseCausesAndTreatmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'causes', 'treatments', 'medications', 'created_at')

admin.site.register(ContactUs, ContactUsAdmin)
admin.site.register(DiseaseCausesAndTreatment, DiseaseCausesAndTreatmentAdmin)
