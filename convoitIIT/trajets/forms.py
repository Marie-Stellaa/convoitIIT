from django import forms
from .models import Trajet, Reservation
from .models import Commune, Trajet, Reservation

class TrajetForm(forms.ModelForm):
    class Meta:
        model = Trajet
        fields = ["conducteur", "telephone", "depart", "arrivee",
                  "date_depart", "places", "prix", "commentaire"]
        widgets = {
            "date_depart": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
        }

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ["passager", "telephone", "places"]

    def __init__(self, *args, trajet, **kwargs):
        super().__init__(*args, **kwargs)
        # le trajet est connu avant la validation (règle R4)
        self.instance.trajet = trajet
class RechercheForm(forms.Form):
    depart = forms.ModelChoiceField(Commune.objects.all(), required=False, label="Départ")
    arrivee = forms.ModelChoiceField(Commune.objects.all(), required=False, label="Arrivée")
    date = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    prix_max = forms.IntegerField(required=False, min_value=0, label="Prix maximum")