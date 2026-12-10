from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from Admins.models import IoTDevice
from Admins.models import PublishedMessage
from .forms import StudentPublishForm
from Admins.models import PublishedMessage

from Admins.models import ActiveDelegation
from django.utils import timezone

# Create your views here.
def userhome(request):
    user = request.user
    return render(request, 'user/userhome.html', {'user':user})


@login_required
def student_my_devices(request):
    devices = IoTDevice.objects.filter(owner=request.user)
    return render(request, 'user/my_devices.html', {'devices': devices})

@login_required
def student_view_messages(request):
    messages = PublishedMessage.objects.all().order_by('-timestamp')
    return render(request, 'user/view_messages.html', {'messages': messages})

@login_required
def student_respond(request):
    if request.method == 'POST':
        form = StudentPublishForm(request.POST, user=request.user)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            return redirect('student_view_messages')
    else:
        form = StudentPublishForm(user=request.user)
    return render(request, 'user/respond_to_device.html', {'form': form})


@login_required
def student_my_delegations(request):
    delegations = ActiveDelegation.objects.filter(delegatee=request.user).order_by('-expires_at')
    return render(request, 'user/my_delegations.html', {'delegations': delegations})
