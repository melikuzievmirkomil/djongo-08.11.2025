from django.contrib import admin
from django.urls import path

from app1.views import *
urlpatterns = [
    path('Bola1/', bola1),
    path('Bola2/', bola2),
    path('Bola3/', bola3),
    path('json/', show_json, name='show_json')
]
