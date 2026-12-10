from django import forms
from Admins.models import IoTDevice, SocialRule
from Admins.models import DeviceRelationship

from Admins.models import PublishedMessage
from django.contrib.auth.models import User
from Admins.models import IoTDevice, DelegationPolicy
from Admins.models import ActiveDelegation

class DeviceRelationshipForm(forms.ModelForm):
    class Meta:
        model = DeviceRelationship
        fields = ['to_device', 'relationship_type']

    def __init__(self, *args, **kwargs):
        user_device = kwargs.pop('user_device')
        super().__init__(*args, **kwargs)

        # Filter to_device choices to show only other devices
        self.fields['to_device'].queryset = IoTDevice.objects.exclude(owner=user_device.owner).exclude(pk=user_device.pk)



class ActiveDelegationForm(forms.ModelForm):
    class Meta:
        model = ActiveDelegation
        fields = ['delegatee', 'device', 'action', 'duration_minutes']

    def __init__(self, *args, **kwargs):
        delegator = kwargs.pop('delegator')
        super().__init__(*args, **kwargs)

        # Filter devices owned by this teacher
        self.fields['device'].queryset = IoTDevice.objects.filter(owner=delegator)
        # Filter delegatees (students only)
        self.fields['delegatee'].queryset = User.objects.exclude(id=delegator.id)



class PublishedMessageForm(forms.ModelForm):
    class Meta:
        model = PublishedMessage
        fields = ['device', 'content']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        # Filter devices the teacher owns or has delegation for
        from Admins.models import ActiveDelegation
        from django.utils import timezone

        owned_devices = IoTDevice.objects.filter(owner=user)
        delegated_devices = IoTDevice.objects.filter(
            id__in=ActiveDelegation.objects.filter(
                delegatee=user,
                action='publish',
                expires_at__gte=timezone.now()
            ).values_list('device_id', flat=True)
        )

        self.fields['device'].queryset = (owned_devices | delegated_devices).distinct()
