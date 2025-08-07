from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import UserProfile

class CreateUserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'username', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        user = User(
            email = validated_data['email'],
            username = validated_data['username'],
            first_name = validated_data['first_name'],
            last_name = validated_data['last_name']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

class CreateUserProfileSerializer(ModelSerializer):
    name = serializers.CharField(max_length = 255)
    email = serializers.EmailField()
    password = serializers.CharField(max_length = 255)
    class Meta :
        model = UserProfile
        fields = ['name', 'email', 'password']
    
    def validate_name(self, name:str):
        n = name.split(' ')
        fname = ''
        lname = ''
        if len(n) < 1:
            raise serializers.ValidationError('name can not be empty')
        fname = n[0]
        if len(n) > 1:
            lname = n[-1]
        return (fname, lname)
    def create(self, validated_data):
        fname, lname = validated_data['name']
        user_serializer = CreateUserSerializer(data={
            'username':validated_data['email'],
            'email':validated_data['email'],
            'password':validated_data['password'],
            'first_name':fname,
            'last_name':lname,
            })
        if not user_serializer.is_valid():
            raise serializers.ValidationError('not valid user data')
        user = user_serializer.save()
        user_profile = UserProfile(user = user)
        user_profile.save()
        return user_profile
    
    def get_name(self, user_profile):
        return f"{user_profile.user.first_name} {user_profile.user.last_name}"

    def get_email(self, user_profile):
        return f"{user_profile.user.email}"

    def get_password(self, user_profile):
        return f"{user_profile.user.password}"

class UserProfileSerializer(ModelSerializer):
    name = serializers.CharField(max_length = 255)
    class Meta:
        model = UserProfile
        fields = ['name','image','phone', 'email', 'address', 'dob','gender']
    
    def validate_name(self, name:str):
        n = name.split(' ')
        fname = ''
        lname = ''
        if len(n) < 1:
            raise serializers.ValidationError('name can not be empty')
        fname = n[0]
        if len(n) > 1:
            lname = n[-1]
        return (fname, lname)
    
    def update(self, instance, validated_data):
        if validated_data.get('name'):
            user :User = instance.user
            user.first_name, user.last_name = validated_data['name']
            user.save()
        return super().update(instance, validated_data)

class GenerateUserTokenSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'password']
