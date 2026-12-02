
from django.shortcuts import render
from .models import InformacoesSite, Jogadora


def inicio(request):
    site = InformacoesSite.objects.first()

    return render(request, 'inicio.html', {
        'site': site
    })


def equipe(request):
    site = InformacoesSite.objects.first()
    jogadoras = Jogadora.objects.all()

    return render(request, 'equipe.html', {
        'site': site,
        'jogadoras': jogadoras
    })


def sobre(request):
    site = InformacoesSite.objects.first()

    return render(request, 'sobre.html', {
        'site': site
    })
