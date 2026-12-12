from django.shortcuts import path
from . import views
urlpatterns=[
    path('members/',views.members,name='members'),
]