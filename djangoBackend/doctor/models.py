from django.db import models
from django.contrib.auth.models import User

def defaultAddr():
    n = dict([("line1", ""), ("line2", "")])
    return n

# Create your models here.
class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor')
    image = models.FileField(upload_to='images/doctor/')
    speciality = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    experience = models.CharField(max_length=255)
    about = models.TextField()
    available = models.BooleanField(default=True)
    fees = models.DecimalField(decimal_places=2, max_digits=8)
    slots_booked = models.JSONField(default=dict , blank=True)
    address = models.JSONField(null=True, blank=True, default=defaultAddr)
    date = models.PositiveBigIntegerField(null= True, blank= True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"
    
    def name(self):
        return f"{self.user.first_name} {self.user.last_name}"
