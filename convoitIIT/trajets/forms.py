from django import forms
from .models import Trajet

class TrajetForm(forms.ModelForm):
    class Meta:
        model = Trajet
        fields = ["conducteur", "telephone", "depart", "arrivee",
                  "date_depart", "places", "prix", "commentaire"]
        widgets = {
            "date_depart": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
        }