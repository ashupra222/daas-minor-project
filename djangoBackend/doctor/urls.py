from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.DoctorList.as_view() , name='doctors'),
]