# admin_app/admin.py

from django.contrib import admin
from .models import IoTDevice

@admin.register(IoTDevice)
class IoTDeviceAdmin(admin.ModelAdmin):
    list_display = ('name', 'device_type', 'owner', 'institution_owned', 'is_active')
    list_filter = ('device_type', 'institution_owned')
    search_fields = ('name', 'brand', 'model')
