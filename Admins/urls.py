from django.urls import path
from Admins.views import *

urlpatterns = [
    path('adminhome/', adminhome, name='adminhome'),
    path('admin_update_userstatus/<int:user_id>/', admin_update_userstatus, name='admin_update_userstatus'),
    path('admiteacherhome/', admiteacherhome, name='admiteacherhome'),
    path('admin_update_teacherstatus/<int:user_id>/', admin_update_teacherstatus, name='admin_update_teacherstatus'),
    path('devices/', device_list, name='device_list'),
    path('devices/add/', add_device, name='add_device'),
    path('devices/<int:pk>/edit/', edit_device, name='edit_device'),
    path('devices/<int:pk>/delete/', delete_device, name='delete_device'),
    path('social_rule_list/', social_rule_list, name='social_rule_list'),
    path('social-rules/add/', add_social_rule, name='add_social_rule'),
    path('social-rules/<int:pk>/edit/', edit_social_rule, name='edit_social_rule'),
    path('social-rules/<int:pk>/delete/', delete_social_rule, name='delete_social_rule'),
    path('delegation_policy_list/', delegation_policy_list, name='delegation_policy_list'),
    path('delegation-policies/add/', add_delegation_policy, name='add_delegation_policy'),
    path('delegation-policies/<int:pk>/edit/', edit_delegation_policy, name='edit_delegation_policy'),
    path('delegation-policies/<int:pk>/delete/', delete_delegation_policy, name='delete_delegation_policy'),
]
