from django.shortcuts import render
from django.http import HttpResponse

def bobo1(request):
    return HttpResponse("Bobo 1")

def bobo2(request):
    return HttpResponse("Bobo 2")

def bobo3(request):
    return HttpResponse("Bobo 3")


