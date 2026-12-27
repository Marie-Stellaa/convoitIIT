from django.db import models

# Create your models here.
class Trajet(models.Model):
    conducteur = models.CharField(max_length= 100)
    depart = models.CharField(max_length= 100)
    arrivee = models.CharField(max_length= 100)
    date_heure = models.DateTimeField()
    places = models.PositiveIntegerField()
    prix = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.depart} → {self.arrivee}"
  