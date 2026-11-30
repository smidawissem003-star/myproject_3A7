from django.contrib import admin
from .models import Appointment
from AccountApp.models import Doctor 
from django.utils import timezone 




# Register your models here.
def confirmed_appointement(model,req,queryset):
    queryset.update(status='CONFIRMED')
@admin.register(Appointment)
class AppointementAdminPers(admin.ModelAdmin):
    list_display=('reason','status','duration_minutes','appointment_date')
    list_filter=('status','appointment_date')
    list_editable=('status',)
    search_fields=('status','reason')
    list_per_page=2
    ordering=('-appointment_date',)
    fieldsets = (
        ('Description', {
            'fields' : ('reason','status','Perspection')
        }),
        ('Date + duration',{
            'fields' : ('appontment_date','duration_minutes')

        }),
        ('Patients/Doctors',{
            'fields' : ('doctor','patient')

        }),
        ('Panification', {
            'fields' : ('created_at','update_at')
        }),
    )
    readonly_fields=('created_at','update_at')
#admin.site.register(Appointment,AppointementAdminPers)