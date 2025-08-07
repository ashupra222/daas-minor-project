from django.db import models
from django.contrib.auth.models import User
from django.utils.html import format_html

def defaultAddr():
    n = dict([("line1", ""), ("line2", "")])
    return n

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    image = models.FileField(upload_to='images/user/', default='/images/user/download.png')
    phone = models.CharField(max_length=32, null= True, blank= True)
    address = models.JSONField(null=True, blank=True, default=defaultAddr)
    gender = models.CharField(max_length=50, default='Not Selected')
    dob = models.CharField(default='Not Selected', max_length=50)

    def __str__(self):
        return f'{self.user.first_name} {self.user.last_name}'
    
    def name(self):
        return f'{self.user.first_name} {self.user.last_name}'

    def email(self):
        return self.user.email
    
    def password(self):
        return 'not accessible here'

    def userImage(self):
        return format_html('<img src="{}" style="max-width:200px; max-height:50px"/>'.format(self.image.url))

    userImage.short_description = "Profile Picture"