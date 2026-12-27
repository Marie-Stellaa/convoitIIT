from django.db.models import F, Sum
from django.db.models.functions import Coalesce
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from ..models import Trajet


def trajets_avec_places():
    return Trajet.objects.select_related("depart", "arrivee").annotate(
        restantes=F("places") - Coalesce(Sum("reservations__places"), 0)
    )


def liste(request):
    trajets = trajets_avec_places().filter(
        date_depart__gte=timezone.now()
    ).order_by("date_depart")
    return render(request, "trajets/liste.html", {"trajets": trajets})


def detail(request, pk):
    trajet = get_object_or_404(trajets_avec_places(), pk=pk)
    reservations = trajet.reservations.all()
    return render(request, "trajets/detail.html",
                  {"trajet": trajet, "reservations": reservations})


def publier(request):
    return render(request, "trajets/publier.html")