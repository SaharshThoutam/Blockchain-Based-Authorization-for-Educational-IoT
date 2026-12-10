from django.urls import path
from teacher.views import *

urlpatterns = [
    path('teacherhome/', teacherhome, name='teacherhome'),
    path('my_devices/', my_devices, name='my_devices'),
    path('my_relationships/', my_relationships, name='my_relationships'),
    path('relationships/create/', create_relationship, name='create_relationship'),
    path('delegate_access/', delegate_access, name='delegate_access'),
    path('my_delegations/', my_delegations, name='my_delegations'),
    path('publish_message/', publish_message, name='publish_message'),
    path('my_messages/', my_messages, name='my_messages'),
]

