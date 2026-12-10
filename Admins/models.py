from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

DEVICE_TYPES = (
    ('tablet', 'Tablet'),
    ('whiteboard', 'Smart Whiteboard'),
    ('camera', 'Camera'),
    ('speaker', 'Smart Speaker'),
)

class IoTDevice(models.Model):
    name = models.CharField(max_length=100)
    device_type = models.CharField(max_length=50, choices=DEVICE_TYPES)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    institution_owned = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.device_type})"


class SocialRule(models.Model):
    RELATIONSHIP_CHOICES = (
        ('CWOR', 'Co-Work Object Relationship'),
        ('ClsOR', 'Class Object Relationship'),
        ('InsOR', 'Institution Object Relationship'),
        ('CLOR', 'Co-Location Object Relationship'),
        ('SOR', 'Social Object Relationship'),
    )

    device = models.ForeignKey(IoTDevice, on_delete=models.CASCADE)
    relationship_type = models.CharField(max_length=50, choices=RELATIONSHIP_CHOICES)

    def __str__(self):
        return f"{self.device.name} allows {self.get_relationship_type_display()}"


class DelegationPolicy(models.Model):
    ACTION_CHOICES = (
        ('publish', 'Publish'),
        ('retrieve', 'Retrieve'),
    )

    delegator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='delegator_policies')
    delegatee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='delegatee_policies')
    device = models.ForeignKey(IoTDevice, on_delete=models.CASCADE)
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    max_duration_minutes = models.IntegerField(default=10)
    can_redelegate = models.BooleanField(default=False)
    priority = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.delegator.username} → {self.delegatee.username} on {self.device.name}"

class DeviceRelationship(models.Model):
    RELATIONSHIP_CHOICES = (
        ('CWOR', 'Co-Work Object Relationship'),
        ('ClsOR', 'Class Object Relationship'),
        ('InsOR', 'Institution Object Relationship'),
        ('CLOR', 'Co-Location Object Relationship'),
        ('SOR', 'Social Object Relationship'),
    )
    from_device = models.ForeignKey(IoTDevice, on_delete=models.CASCADE, related_name='from_relationships')
    to_device = models.ForeignKey(IoTDevice, on_delete=models.CASCADE, related_name='to_relationships')
    relationship_type = models.CharField(max_length=50, choices=RELATIONSHIP_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.from_device.name} ↔ {self.to_device.name} ({self.relationship_type})"

class ActiveDelegation(models.Model):
    delegator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='active_delegator')
    delegatee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='active_delegatee')
    device = models.ForeignKey(IoTDevice, on_delete=models.CASCADE)
    action = models.CharField(max_length=50)
    start_time = models.DateTimeField(auto_now_add=True)
    duration_minutes = models.PositiveIntegerField()
    expires_at = models.DateTimeField(blank=True)

    def save(self, *args, **kwargs):
        self.expires_at = self.start_time + timedelta(minutes=self.duration_minutes)
        super().save(*args, **kwargs)

    def is_active(self):
        return timezone.now() <= self.expires_at

    def __str__(self):
        return f"{self.delegator.username} → {self.delegatee.username} ({self.action}) on {self.device.name}"

class PublishedMessage(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    device = models.ForeignKey(IoTDevice, on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.name} ← {self.sender.username}"
