from rest_framework.exceptions import ValidationError
from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from doctor.serializers import ListDoctorSerializer
from .models import Appointment
from datetime import date

class BookAppointmentSerializer(ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['docId', 'date' ,'slotTime', 'userId']

    def validate_slotTime(self, st):
        if not st:
            raise ValidationError('Time slot can not be empty.')
        return st
    
    def create(self, validated_data):
        doctor = validated_data['docId']
        slotDate:date = validated_data['date']
        if doctor.slots_booked.get(slotDate.strftime("%#d_%#m_%Y")):
            doctor.slots_booked[slotDate.strftime("%#d_%#m_%Y")].append(validated_data['slotTime'])
        else:
            doctor.slots_booked[slotDate.strftime("%#d_%#m_%Y")] = [validated_data['slotTime']]
        doctor.save()
        validated_data['amount'] = doctor.fees
        return super().create(validated_data)

class ListAppointmentSerializer(ModelSerializer):
    slotDate = serializers.SerializerMethodField()
    docData = serializers.SerializerMethodField()
    class Meta:
        model = Appointment
        fields = ['id', 'docData', 'slotDate', 'amount', 'cancelled', 'payment', 'iscompleted', 'slotTime']
    
    def get_slotDate(self, obj : Appointment):
        return obj.date.strftime('%#d_%#m_%Y')
    
    def get_docData(self, obj : Appointment):
        doc_serializer = ListDoctorSerializer(obj.docId)
        return doc_serializer.data


class CancelAppointmentSerializer(ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id']
    
    def save(self, **kwargs):
        return super().save(**kwargs)
    