from django.shortcuts import render

from app_novedades.models import NoticiaPage, EventoPage

def home(request):
    noticias=NoticiaPage.objects.all().order_by("-first_published_at","-id")[:3]
    eventos=EventoPage.objects.all().order_by("-fecha","-id")[:3]
    return render(request, 'home.html', {'noticias': noticias, 'eventos': eventos})

def sobre_nosotros(request):
    return render(request, 'sobre_nosotros.html')