from django.shortcuts import render, redirect
from Admins.models import IoTDevice
from django.contrib.auth.decorators import login_required
from Admins.models import DeviceRelationship
from .forms import DeviceRelationshipForm
from Admins.models import IoTDevice, SocialRule
from Admins.models import ActiveDelegation
from Admins.models import DelegationPolicy
from .forms import ActiveDelegationForm
from Admins.models import PublishedMessage
from .forms import PublishedMessageForm

# Create your views here.
def teacherhome(request):
    user = request.user
    return render(request, 'teacher/teacherhome.html', {'user':user})

@login_required
def my_devices(request):
    devices = IoTDevice.objects.filter(owner=request.user)
    return render(request, 'teacher/my_devices.html', {'devices': devices})


@login_required
def my_relationships(request):
    my_devices = IoTDevice.objects.filter(owner=request.user)
    relationships = DeviceRelationship.objects.filter(from_device__in=my_devices)
    return render(request, 'teacher/my_relationships.html', {
        'relationships': relationships
    })

@login_required
def create_relationship(request):
    my_devices = IoTDevice.objects.filter(owner=request.user)

    if request.method == 'POST':
        from_device_id = request.POST.get('from_device')
        from_device = IoTDevice.objects.get(id=from_device_id)

        form = DeviceRelationshipForm(request.POST, user_device=from_device)
        if form.is_valid():
            relationship_type = form.cleaned_data['relationship_type']
            to_device = form.cleaned_data['to_device']

            # Check if the social rule allows this type
            rule_exists = SocialRule.objects.filter(
                device=from_device,
                relationship_type=relationship_type
            ).exists()

            if not rule_exists:
                form.add_error('relationship_type', 'This relationship type is not allowed for this device.')
            else:
                # Check if already related
                exists = DeviceRelationship.objects.filter(
                    from_device=from_device,
                    to_device=to_device,
                    relationship_type=relationship_type
                ).exists()

                if exists:
                    form.add_error(None, 'This relationship already exists.')
                else:
                    relation = form.save(commit=False)
                    relation.from_device = from_device
                    relation.save()
                    return redirect('my_relationships')
    else:
        form = None
        if my_devices.exists():
            form = DeviceRelationshipForm(user_device=my_devices.first())

    return render(request, 'teacher/create_relationship.html', {
        'form': form,
        'my_devices': my_devices
    })

@login_required
def my_delegations(request):
    delegations = ActiveDelegation.objects.filter(delegator=request.user)
    return render(request, 'teacher/my_delegations.html', {'delegations': delegations})



@login_required
def delegate_access(request):
    if request.method == 'POST':
        form = ActiveDelegationForm(request.POST, delegator=request.user)
        if form.is_valid():
            delegatee = form.cleaned_data['delegatee']
            device = form.cleaned_data['device']
            action = form.cleaned_data['action']
            duration = form.cleaned_data['duration_minutes']

            # Check policy
            allowed = DelegationPolicy.objects.filter(
                delegator=request.user,
                delegatee=delegatee,
                device=device,
                action=action
            ).exists()

            if allowed:
                delegation = form.save(commit=False)
                delegation.delegator = request.user
                delegation.save()
                return redirect('my_delegations')
            else:
                form.add_error(None, 'Delegation not allowed as per policy.')
    else:
        form = ActiveDelegationForm(delegator=request.user)

    return render(request, 'teacher/delegate_access.html', {'form': form})




@login_required
def publish_message(request):
    if request.method == 'POST':
        form = PublishedMessageForm(request.POST, user=request.user)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            return redirect('my_messages')
    else:
        form = PublishedMessageForm(user=request.user)
    return render(request, 'teacher/publish_message.html', {'form': form})

@login_required
def my_messages(request):
    messages = PublishedMessage.objects.filter(sender=request.user).order_by('-timestamp')
    return render(request, 'teacher/my_messages.html', {'messages': messages})
