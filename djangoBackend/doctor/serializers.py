from rest_framework import serializers
from .models import Doctor

class ListDoctorSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    name = serializers.SerializerMethodField()
    class Meta:
        model = Doctor
        fields = ['id','available', 'image', 'name', 'speciality', 'degree', 'experience', 'about', 'fees', 'slots_booked', 'address','date']
    
    def get_image(self, doctor):
        return 'https://project-daas-backend.ashu.website' + doctor.image.url
    
    def get_name(self, doctor):
        return f"{doctor.user.first_name} {doctor.user.last_name}"