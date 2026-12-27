from django.urls import path
from trajets import views

urlpatterns = [
    path("", views.liste, name="liste"),
    path("trajet/<int:pk>/", views.detail, name="detail"),
    path("trajet/nouveau/", views.publier, name="publier"),
    path("trajet/<int:pk>/modifier/", views.modifier, name="modifier"),
    path("statistiques/", views.statistiques, name="statistiques"),
]