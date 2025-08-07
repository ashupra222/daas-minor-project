from django.contrib import admin
from django.db.models import Model
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    fields = ['patient', 'slotTime', 'amount', 'date', 'cancelled', 'payment', 'iscompleted']
    exclude = ['userId', 'docId']
    list_display = ['patient', '__str__']
    list_filter = ['payment', 'cancelled', 'iscompleted']


    def get_queryset(self, request):
        if not request.user.is_superuser:
            qs =  super().get_queryset(request).filter(docId = request.user.doctor)
            return qs
        return super().get_queryset(request)

