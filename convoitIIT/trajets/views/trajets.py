from django.db.models import F, Sum
from django.db.models.functions import Coalesce
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from django.shortcuts import redirect
from ..forms import TrajetForm, ReservationForm
from ..models import Trajet
from django.db.models import Avg, Count
from ..forms import RechercheForm
from ..models import Commune, Reservation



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
    form = ReservationForm(request.POST or None, trajet=trajet)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Réservation enregistrée.")
        return redirect(trajet)
    reservations = trajet.reservations.all()
    return render(request, "trajets/detail.html",
                  {"trajet": trajet, "reservations": reservations, "form": form})


def enregistrer_trajet(request, trajet, titre, message):
    form = TrajetForm(request.POST or None, instance=trajet)
    if request.method == "POST" and form.is_valid():
        trajet = form.save()
        messages.success(request, message)
        return redirect(trajet)
    return render(request, "trajets/publier.html",
                  {"form": form, "titre": titre})

def publier(request):
    return enregistrer_trajet(request, None, "Proposer un trajet", "Trajet publié.")

def modifier(request, pk):
    trajet = get_object_or_404(Trajet, pk=pk)
    return enregistrer_trajet(request, trajet, "Modifier le trajet", "Trajet modifié.")

def liste(request):
    trajets = trajets_avec_places().filter(
        date_depart__gte=timezone.now()).order_by("date_depart")
    form = RechercheForm(request.GET or None)
    if form.is_valid():
        d = form.cleaned_data
        if d["depart"]:
            trajets = trajets.filter(depart=d["depart"])
        if d["arrivee"]:
            trajets = trajets.filter(arrivee=d["arrivee"])
        if d["date"]:
            trajets = trajets.filter(date_depart__date=d["date"])
        if d["prix_max"] is not None:
            trajets = trajets.filter(prix__lte=d["prix_max"])
    return render(request, "trajets/liste.html", {"trajets": trajets, "form": form})

def statistiques(request):
    contexte = {
        **Trajet.objects.aggregate(nombre=Count("id"), prix_moyen=Avg("prix")),
        **Reservation.objects.aggregate(
            total_places=Sum("places"),
            montant=Sum(F("places") * F("trajet__prix")),
        ),
        "communes": Commune.objects.annotate(n=Count("departs"))
                    .filter(n__gt=0).order_by("-n", "nom"),
    }
    return render(request, "trajets/statistiques.html", contexte)

def annuler_reservation(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    trajet = reservation.trajet
    if request.method == "POST":
        reservation.delete()
        messages.success(request, "Réservation annulée.")
        return redirect(trajet)
    return render(request, "trajets/annuler.html", {"reservation": reservation})