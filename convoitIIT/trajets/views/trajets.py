from django.shortcuts import render, get_object_or_404
from ..models import Trajet

def liste(request):
    trajets = Trajet.objects.all()
    return render(request, "trajets/liste.html", {"trajets": trajets})

def detail(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)
    return render(request, "trajets/detail.html", {"trajet": trajet})

def publier(request):
    return render(request, "trajets/publier.html")