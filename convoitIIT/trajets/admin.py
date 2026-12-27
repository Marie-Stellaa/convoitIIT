import re
from datetime import timedelta

from django import forms
from django.contrib import admin
from django.contrib.admin.widgets import AdminSplitDateTime
from django.utils import timezone

from .models import Commune, Trajet, Reservation


class DateRelativeField(forms.DateField):
    def to_python(self, value):
        if isinstance(value, str):
            resultat = re.fullmatch(r"[Jj]\s*\+\s*(\d{1,3})", value.strip())
            if resultat:
                jours = int(resultat.group(1))
                return timezone.localdate() + timedelta(days=jours)
        return super().to_python(value)


class DateHeureField(forms.SplitDateTimeField):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # on remplace le champ date, on garde le champ heure
        self.fields = (DateRelativeField(), self.fields[1])


class TrajetAdminForm(forms.ModelForm):
    date_heure = DateHeureField(label="Date et heure", widget=AdminSplitDateTime)

    class Meta:
        model = Trajet
        fields = "__all__"


class ReservationInline(admin.TabularInline):
    model = Reservation
    extra = 1


@admin.register(Trajet)
class TrajetAdmin(admin.ModelAdmin):
    form = TrajetAdminForm
    list_display = ["__str__", "date_depart", "places",
                    "places_reservees", "places_restantes", "complet"]
    inlines = [ReservationInline]


admin.site.register(Commune)