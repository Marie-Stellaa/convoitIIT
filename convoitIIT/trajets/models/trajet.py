from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone
from .commune import Commune

telephone_valide = RegexValidator(
    r"^(01|05|07|21|25|27)[0-9]{8}\Z",
    "Numéro ivoirien invalide (10 chiffres).",
)


class Trajet(models.Model):
    conducteur = models.CharField(max_length=80)
    telephone = models.CharField(max_length=10, validators=[telephone_valide])
    depart = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="departs")
    arrivee = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="arrivees")
    date_depart = models.DateTimeField()
    places = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(6)])
    prix = models.PositiveIntegerField(validators=[MaxValueValidator(5000)])
    commentaire = models.TextField(blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)

    def clean(self):
        erreurs = {}
        if self.depart_id and self.depart_id == self.arrivee_id:
            erreurs["arrivee"] = "La commune d’arrivée doit être différente du départ."
        if self.date_depart and self.date_depart <= timezone.now():
            erreurs["date_depart"] = "Le départ doit être dans le futur."
        if erreurs:
            raise ValidationError(erreurs)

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