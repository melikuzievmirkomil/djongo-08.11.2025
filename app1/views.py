from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
import json
import os
from django.conf import settings

def bola1(request):
    return HttpResponse("Bola 1")

def bola2(request):
    return HttpResponse("Bola 2")

def bola3(request):
    return HttpResponse("Bola 3")

def show_json(request):
    """
    app1 ichidagi n71.json faylni o‘qib brauzerda chiqaradi
    """
    # Faylning to‘liq yo‘li (config/settings.py dagi BASE_DIR asosida)
    file_path = os.path.join(settings.BASE_DIR, 'app1', 'n71.json')
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        # JSON ma’lumotni brauzerda ko‘rsatamiz
        return JsonResponse(data, safe=False)
    except FileNotFoundError:
        return JsonResponse({'error': 'Fayl topilmadi'}, status=404)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON formatida xato'}, status=400)


