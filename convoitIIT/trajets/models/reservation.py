from django.db import models
from .trajet import Trajet

class Reservation(models.Model):
    trajet = models.ForeignKey(
        Trajet, on_delete=models.CASCADE, related_name="reservations"
    )
    passager = models.CharField(max_length=100)
    telephone = models.CharField(max_length=10, default="")
    places = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.passager} : {self.places} place(s)"