from rest_framework.generics import CreateAPIView, ListAPIView, UpdateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Appointment
from .serializers import BookAppointmentSerializer, ListAppointmentSerializer, CancelAppointmentSerializer
from datetime import date

class BookAppointment(CreateAPIView):
    serializer_class = BookAppointmentSerializer
    permission_classes = [IsAuthenticated]
    queryset = Appointment.objects.all()

    def create(self, request, *args, **kwargs):
        try:
            d, m, y = list(map(int,request.data['slotDate'].split('_')))
            slotDate = date(y, m, d)
            serializer:BookAppointmentSerializer = self.get_serializer(data = {
                'userId': request.user.profile.id,
                'docId' : request.data['docId'],
                'date' : slotDate,
                'slotTime' : request.data['slotTime']
            })
            serializer.is_valid(raise_exception = True)
            serializer.save()
        except ValidationError:
            print(serializer.errors)
            return Response({"success": False, "message": "data is not valid"})
        except Exception as e:
            print(e)
            return Response({"success": False, "message": "something went wrong"})
        return Response({"success": True, "message": "appointment booked"})

class ListAppointment(ListAPIView):
    serializer_class = ListAppointmentSerializer
    permission_classes = [ IsAuthenticated]
    queryset = Appointment.objects.all()
    
    def get_queryset(self):
        return super().get_queryset().filter(userId = self.request.user.profile)
    
    def finalize_response(self, request, response, *args, **kwargs):
        response.data = {'appointments' : response.data}
        return super().finalize_response(request, response, *args, **kwargs)

class CancelAppointment(UpdateAPIView):
    serializer_class = CancelAppointmentSerializer
    queryset = Appointment.objects.all()
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        try:
            aptmnt:Appointment =  self.get_queryset()
            aptDate:date = aptmnt.date
            slots :list = aptmnt.docId.slots_booked[aptDate.strftime('%#d_%#m_%Y')]
            if aptmnt.slotTime in slots:
                slots.remove(aptmnt.slotTime)
            if len(slots) < 1:
                del aptmnt.docId.slots_booked[aptDate.strftime('%#d_%#m_%Y')]
            aptmnt.docId.save()
            aptmnt.cancelled = True
            aptmnt.save()
            return Response({"success" : True, "message": "appointment Cancelled."})
        except:
            return Response({"success" : False, "message": "something went wrong"})

    
    def get_queryset(self):
        return super().get_queryset().get(id = self.request.data.get('aid'))