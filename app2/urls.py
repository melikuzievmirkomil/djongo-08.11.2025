from django.contrib import admin
from django.urls import path

from app2.views import *
urlpatterns = [
    path('Ota1/', ota1),
    path('Ota2/', ota2),
    path('Ota3/', ota3),
]
