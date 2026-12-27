from django.urls import path
from trajets import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", views.liste, name="liste"),
    path("trajet/<int:pk>/", views.detail, name="detail"),
    path("trajet/nouveau/", views.publier, name="publier"),
    path("trajet/<int:pk>/modifier/", views.modifier, name="modifier"),
    path("statistiques/", views.statistiques, name="statistiques"),
    path("reservation/<int:pk>/annuler/", views.annuler_reservation, name="annuler"),
    path("inscription/", views.inscription, name="inscription"),
path("connexion/", auth_views.LoginView.as_view( template_name="trajets/connexion.html"), name="connexion"),
path("deconnexion/", auth_views.LogoutView.as_view(), name="deconnexion"),
]