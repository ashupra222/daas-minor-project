from django.db import models
from user.models import UserProfile
from doctor.models import Doctor

# Create your models here.

class Appointment(models.Model):
    userId = models.ForeignKey(UserProfile, on_delete=models.PROTECT)
    docId = models.ForeignKey(Doctor, on_delete=models.PROTECT)
    slotTime = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    date =  models.DateField()
    cancelled = models.BooleanField(default=False)
    payment = models.BooleanField(default=False)
    iscompleted = models.BooleanField(default=False)

    def __str__(self):
        return str(self.date)+ " " + self.slotTime
    
    def patient(self):
        return f"{self.userId.user.first_name} {self.userId.user.last_name}"