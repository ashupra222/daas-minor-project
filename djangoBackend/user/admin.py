from django.contrib import admin
from django.db.models import JSONField
from django_json_widget.widgets import JSONEditorWidget
from .models import UserProfile

@admin.register(UserProfile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = ['userImage', 'name']
    list_display_links = ['userImage', 'name']
    readonly_fields = ['user']
    fields = ['user', 'image', 'phone', 'address', 'dob', 'gender']
    formfield_overrides = {
        JSONField: {'widget': JSONEditorWidget(options={'modes': ['form'], 'mode':'form', 'search': False}, height='150px', attrs={'line1':True})}
    }