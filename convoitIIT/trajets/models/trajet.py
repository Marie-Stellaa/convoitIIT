from django.db import models
from django.urls import reverse
from .commune import Commune


class Trajet(models.Model):
    conducteur = models.CharField(max_length=100)
    telephone = models.CharField(max_length=10, default="")
    depart = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="departs"
    )
    arrivee = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="arrivees"
    )
    date_heure = models.DateTimeField()
    places = models.PositiveIntegerField()
    prix = models.PositiveIntegerField()

    @property
    def places_reservees(self):
        total = self.reservations.aggregate(total=models.Sum("places"))["total"]
        return total or 0

    @property
    def places_restantes(self):
        return self.places - self.places_reservees

    @property
    def complet(self):
        return self.places_restantes <= 0

    def __str__(self):
        return f"{self.depart} → {self.arrivee}"

    def get_absolute_url(self):
        return reverse("detail", args=[self.pk])