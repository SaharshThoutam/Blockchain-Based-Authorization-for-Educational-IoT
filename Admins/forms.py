from django import forms
from .models import IoTDevice, SocialRule, DelegationPolicy

class IoTDeviceForm(forms.ModelForm):
    class Meta:
        model = IoTDevice
        fields = '__all__'

class SocialRuleForm(forms.ModelForm):
    class Meta:
        model = SocialRule
        fields = '__all__'

class DelegationPolicyForm(forms.ModelForm):
    class Meta:
        model = DelegationPolicy
        fields = '__all__'
