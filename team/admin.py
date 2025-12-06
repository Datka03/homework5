from django.contrib import admin
from .models import Settings

@admin.register(Settings)
class SettingsAdmin(admin.ModelAdmin):
    list_display = ('title', 'email', 'phone', 'address', 'logo')
    about = ('title', 'description', 'logo', 'phone', 'address','schedule')
    

