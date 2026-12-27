from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from .trajet import Trajet, telephone_valide

class Reservation(models.Model):
    trajet = models.ForeignKey(Trajet, on_delete=models.CASCADE, related_name="reservations")
    passager = models.CharField(max_length=80)
    telephone = models.CharField(max_length=10, validators=[telephone_valide])
    places = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    cree_le = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.trajet_id and self.places:
            autres = self.trajet.reservations.exclude(pk=self.pk)
            total = autres.aggregate(t=models.Sum("places"))["t"] or 0
            reste = self.trajet.places - total
            if self.places > reste:
                raise ValidationError(
                    {"places": f"Il ne reste que {reste} place(s) sur ce trajet."})