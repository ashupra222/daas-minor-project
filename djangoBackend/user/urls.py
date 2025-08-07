from django.urls import include, re_path
from .views import CreateUser, RetriveUser, UpdateUser, GenerateToken


urlpatterns = [
    re_path(r'register/?$', CreateUser.as_view(), name='register'),
    re_path(r'get-profile/?$', RetriveUser.as_view(), name='get_profile'),
    re_path(r'update-profile/?$', UpdateUser.as_view(), name='update_profile'),
    re_path(r'login/?$', GenerateToken.as_view(), name='login'),
    re_path(r'', include('appointment.urls')),
]