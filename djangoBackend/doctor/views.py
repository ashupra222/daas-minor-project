from rest_framework.generics import ListAPIView
from .models import Doctor
from .serializers import ListDoctorSerializer


class DoctorList(ListAPIView):
    queryset = Doctor.objects.all()
    serializer_class = ListDoctorSerializer

    # def list(self, request, *args, **kwargs):
    #     queryset = self.get_queryset()
    #     serializer = ListDoctorSerializer(queryset, many = True)
    #     return Response({"success":True, "doctors":serializer.data})

    def finalize_response(self, request, response, *args, **kwargs):
        response.data = {"success" :True, "doctors": response.data}
        return super().finalize_response(request, response, *args, **kwargs)