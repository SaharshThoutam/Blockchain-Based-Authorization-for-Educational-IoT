from django.urls import path
from Users.views import *

urlpatterns = [
    path('userhome/', userhome, name='userhome'),
    path('student_my_devices/', student_my_devices, name='student_my_devices'),
    path('student_view_messages/', student_view_messages, name='student_view_messages'),
     path('student_respond/', student_respond, name='student_respond'),
     path('student_my_delegations/', student_my_delegations, name='student_my_delegations'),

]
