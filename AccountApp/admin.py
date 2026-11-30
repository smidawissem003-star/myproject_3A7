from django.contrib import admin
from .models import User, Doctor, Patient, Speciality
from AppointmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin
# Register your models here.
#admin.site.register(User)
class AppointmentStacked(admin.TabularInline):
    model=Appointment
    extra=1    
class DoctorPersoClass(admin.ModelAdmin):
    inlines=[AppointmentStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
           obj.set_password(obj.password)
        return super().save   
admin.site.register(Doctor,DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Speciality)