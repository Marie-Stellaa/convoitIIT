from django.shortcuts import render
from .models import Trajet

# Create your views here.
def liste(request):
    trajets = Trajet.objects.all()
    return render(request, "trajets/liste.html", {"trajets": trajets})

def publier(request):
    return render(request, "trajet/publier.html")