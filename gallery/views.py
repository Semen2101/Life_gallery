from django.shortcuts import render
from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Привет! Это мой альбом жизни. Сайт в разработке.")
# Create your views here.
