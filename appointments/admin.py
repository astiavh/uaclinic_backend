from django.contrib import admin, messages
from .models import Appointment


class AppointmentAdmin(admin.ModelAdmin):
    # Customizes how appointments are displayed, filtered, and searched in Django admin

    list_display = ('patient', 'doctor', 'date_time', 'status')
    list_filter = ('status', 'date_time')
    search_fields = ('patient__username', 'doctor__username')
    actions = ['approve_appointments', 'reject_appointments']

    def approve_appointments(self, request, queryset):
        updated = queryset.update(status='Approved')
        self.message_user(request, f'{updated} appointment(s) approved.', messages.SUCCESS)
    approve_appointments.short_description = "Approve selected appointments"

    def reject_appointments(self, request, queryset):
        updated = queryset.update(status='Rejected')
        self.message_user(request, f'{updated} appointment(s) rejected.', messages.ERROR)
    reject_appointments.short_description = "Reject selected appointments"

admin.site.register(Appointment, AppointmentAdmin)
