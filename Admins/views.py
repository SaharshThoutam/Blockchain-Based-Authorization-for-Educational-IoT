from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from .models import IoTDevice
from .forms import IoTDeviceForm
from django.contrib.auth.decorators import user_passes_test
from .models import SocialRule
from .forms import SocialRuleForm
from .models import DelegationPolicy
from .forms import DelegationPolicyForm

def adminhome(request):
    users = User.objects.filter(is_staff=False, is_superuser=False) 
    return render(request, "admin/adminhome.html", {"users": users})

def admiteacherhome(request):
    users = User.objects.filter(is_staff=True, is_superuser=False) 
    return render(request, "admin/adminteacherhome.html", {"users": users})

def admin_update_userstatus(request, user_id):
    try:
        user = User.objects.get(id=user_id)
        
        # Toggle the is_active status
        user.is_active = not user.is_active
        user.save()

        # Display message based on the action
        if user.is_active:
            messages.success(request, f"User {user.username} has been activated.")
        else:
            messages.success(request, f"User {user.username} has been deactivated.")
        
        return redirect('adminhome') 
    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('adminhome')
    
def admin_update_teacherstatus(request, user_id):
    try:
        user = User.objects.get(id=user_id)
        
        # Toggle the is_active status
        user.is_active = not user.is_active
        user.save()

        # Display message based on the action
        if user.is_active:
            messages.success(request, f"User {user.username} has been activated.")
        else:
            messages.success(request, f"User {user.username} has been deactivated.")
        
        return redirect('admiteacherhome')  
    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('admiteacherhome')
    
def is_admin(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(is_admin)
def device_list(request):
    devices = IoTDevice.objects.all()
    return render(request, 'admin/device_list.html', {'devices': devices})

@user_passes_test(is_admin)
def add_device(request):
    form = IoTDeviceForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('device_list')
    return render(request, 'admin/device_form.html', {'form': form})

@user_passes_test(is_admin)
def edit_device(request, pk):
    device = get_object_or_404(IoTDevice, pk=pk)
    form = IoTDeviceForm(request.POST or None, instance=device)
    if form.is_valid():
        form.save()
        return redirect('device_list')
    return render(request, 'admin/device_form.html', {'form': form})

@user_passes_test(is_admin)
def delete_device(request, pk):
    device = get_object_or_404(IoTDevice, pk=pk)
    device.delete()
    return redirect('device_list')



@user_passes_test(is_admin)
def social_rule_list(request):
    rules = SocialRule.objects.select_related('device').all()
    return render(request, 'admin/social_rule_list.html', {'rules': rules})

@user_passes_test(is_admin)
def add_social_rule(request):
    form = SocialRuleForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('social_rule_list')
    return render(request, 'admin/social_rule_form.html', {'form': form})

@user_passes_test(is_admin)
def edit_social_rule(request, pk):
    rule = get_object_or_404(SocialRule, pk=pk)
    form = SocialRuleForm(request.POST or None, instance=rule)
    if form.is_valid():
        form.save()
        return redirect('social_rule_list')
    return render(request, 'admin/social_rule_form.html', {'form': form})

@user_passes_test(is_admin)
def delete_social_rule(request, pk):
    rule = get_object_or_404(SocialRule, pk=pk)
    rule.delete()
    return redirect('social_rule_list')

@user_passes_test(is_admin)
def delegation_policy_list(request):
    policies = DelegationPolicy.objects.select_related('delegator', 'delegatee', 'device').all()
    return render(request, 'admin/delegation_policy_list.html', {'policies': policies})

@user_passes_test(is_admin)
def add_delegation_policy(request):
    form = DelegationPolicyForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('delegation_policy_list')
    return render(request, 'admin/delegation_policy_form.html', {'form': form})

@user_passes_test(is_admin)
def edit_delegation_policy(request, pk):
    policy = get_object_or_404(DelegationPolicy, pk=pk)
    form = DelegationPolicyForm(request.POST or None, instance=policy)
    if form.is_valid():
        form.save()
        return redirect('delegation_policy_list')
    return render(request, 'admin/delegation_policy_form.html', {'form': form})

@user_passes_test(is_admin)
def delete_delegation_policy(request, pk):
    policy = get_object_or_404(DelegationPolicy, pk=pk)
    policy.delete()
    return redirect('delegation_policy_list')
