from django.contrib.auth.models import User
from rest_framework.generics import CreateAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from .serializers import CreateUserProfileSerializer, UserProfileSerializer, GenerateUserTokenSerializer
from .models import UserProfile
from .utils import get_tokens_for_user
import json


class CreateUser(CreateAPIView):
    serializer_class = CreateUserProfileSerializer
    queryset = UserProfile.objects.all()

    def create(self, request, *args, **kwargs):
        try :
            profile_serializer = CreateUserProfileSerializer(data={
                "name" : request.data['name'],
                "email" : request.data['email'],
                "password" : request.data['password'],
            })
            
            if not profile_serializer.is_valid():
                return Response({"success" : False, "message": "invalid data."})
            profile = profile_serializer.save()
        except ValidationError as e:
            return Response({"success" : False, "message": "data validation error"})
        except Exception as e:
            print(e)
            return Response({"success" : False, "message": "something wen wrong"})

        tokens = get_tokens_for_user(profile.user)
        return Response({"success" : True, "token": tokens['access']})


class RetriveUser(RetrieveAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    queryset = UserProfile.objects.all()

    def retrieve(self, request, *args, **kwargs):
        user_profile = UserProfile.objects.get(user = request.user)
        serializer = self.get_serializer(user_profile)
        return Response({'success':True,'userData':serializer.data})

class UpdateUser(UpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    queryset = UserProfile.objects.all()

    def update(self, request, *args, **kwargs):
        up = self.get_queryset().get(user = request.user)
        print(request.data)
        data = dict()
        for key, value in request.data.items():
            if key == 'address':
                data[key] = json.loads(value)
                continue
            data[key] = value
        serializer = self.get_serializer(up, data = data, partial = True)
        if serializer.is_valid():
            serializer.update(up , serializer.validated_data)
            return Response({"success" : True, 'message':'profile updated'})
        return Response({"success" : False, 'message':f'data not valid'})
            

class GenerateToken(CreateAPIView):
    serializer_class = GenerateUserTokenSerializer
    queryset = User.objects.all()

    def create(self, request, *args, **kwargs):
        try:
            user = self.get_queryset().get(email = request.data['email'])
            if not user.check_password(request.data['password']):
                return Response({'success' : False, "message": "password incorrect."})
            up = UserProfile.objects.get(user = user)
        except User.DoesNotExist:
            return Response({'success' : False, "message": "email doesn't exist."})
        except UserProfile.DoesNotExist:
            return Response({'success' : False, "message": "user not linked with any profile."})
        tokens = get_tokens_for_user(user)
        return Response({'success' : True, "token": tokens['access']})




