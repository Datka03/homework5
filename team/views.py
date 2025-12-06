from django.shortcuts import render
from .models import Settings as SettingsModel


def index(request):
    settings = SettingsModel.objects.last()
    return render(request, 'index.html', locals())

def about(request):
    settings = SettingsModel.objects.last()
    return render(request, 'about.html', locals())
