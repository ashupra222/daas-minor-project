from django.urls.conf import path
from .views import BookAppointment, ListAppointment, CancelAppointment

urlpatterns = [
    path('book-appointment', BookAppointment.as_view(), name='book-appointment'),
    path('cancel-appointment', CancelAppointment.as_view(), name='cancel-appointment'),
    path('appointments', ListAppointment.as_view(), name='appointments'),
]