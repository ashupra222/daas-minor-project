# for type annotations only
from django.http.request import HttpRequest
from django.db.models.query import QuerySet
from typing import Any

# used imports
from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from django.db.models import JSONField
from django.forms import widgets
from django.utils.html import format_html
from django_json_widget.widgets import JSONEditorWidget
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    def docImage(self, obj):
        return format_html('<img src="{}" style="width:100px; height:100px"/>'.format(obj.image.url))
    
    def docDetail(self, obj):
        return format_html(f"<p><b>Name: {obj.user.first_name} {obj.user.last_name}</b></p>     \
            <p>Degree : {obj.degree} | Experience : {obj.experience}</p>    \
            <p>About : {obj.about}   </p> \
        ")

    docImage.short_description = "Profile Picture"
    docDetail.short_description = "Detail"
    list_display = ['id', 'docImage', 'docDetail']
    list_display_links = ['docImage', 'docDetail']
    list_filter = ['speciality', 'experience', 'degree', 'available',]
    exclude = ['slots_booked', 'date']
    formfield_overrides = {
        JSONField: {'widget': JSONEditorWidget(options={'modes': ['form'], 'mode':'form', 'search': False}, height='150px', attrs={'line1':True})}
    }

    def get_readonly_fields(self, request, obj = ...):
        if not request.user.is_superuser:
            return tuple(['user'])
        return super().get_readonly_fields(request, obj)

    def get_queryset(self, request: HttpRequest) -> QuerySet[Any]:
        if request.user.is_superuser:
            return super().get_queryset(request)
        return super().get_queryset(request).filter(user = request.user)


class CustomUserAdmin(UserAdmin):
    list_display = ['email', 'first_name', 'last_name']

    def get_fieldsets(self, request, obj=None):
        if not request.user.is_superuser:
            fieldsets = list(super().get_fieldsets(request, obj))
            newfs = []
            for fs in fieldsets:
                if fs[0] != 'Permissions' and fs[0] != 'Important dates':
                    newfs.append(fs)
                if fs[0] == None:
                    fs[1]['fields'] = tuple(['password'])
            return newfs
        return super().get_fieldsets(request, obj)
    
    def get_queryset(self, request: HttpRequest) -> QuerySet[Any]:
        if request.user.is_superuser:
            return super().get_queryset(request)
        return super().get_queryset(request).filter(id = request.user.id)

    def get_list_filter(self, request):
        if not request.user.is_superuser:
            return ()
        return super().get_list_filter(request)
    
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)