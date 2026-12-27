from django.urls import path
from trajets import views

urlpatterns=[
    path("", views.liste, name="liste"),
        path("publier/", views.publier, name="publier"),
        path("<int:pk>/", views.detail, name="detail"),
        path("<int:pk>/modifier/", views.modifier, name="modifier"),
]