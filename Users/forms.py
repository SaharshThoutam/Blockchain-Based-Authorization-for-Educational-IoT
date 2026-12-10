from django import forms
from Admins.models import PublishedMessage
from Admins.models import IoTDevice
from Admins.models import ActiveDelegation
from django.utils import timezone

class StudentPublishForm(forms.ModelForm):
    class Meta:
        model = PublishedMessage
        fields = ['device', 'content']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        # Devices with active delegation or student-owned
        owned_devices = IoTDevice.objects.filter(owner=user)
        delegated_devices = IoTDevice.objects.filter(
            id__in=ActiveDelegation.objects.filter(
                delegatee=user,
                action='publish',
                expires_at__gte=timezone.now()
            ).values_list('device_id', flat=True)
        )

        self.fields['device'].queryset = (owned_devices | delegated_devices).distinct()
