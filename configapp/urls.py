from django.contrib import admin
from django.urls import path

from configapp.views import *
urlpatterns = [
    path('Bobo1/', bobo1),
    path('Bobo2/', bobo2),
    path('Bobo3/', bobo3),
]
