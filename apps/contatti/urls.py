from django.urls import path
from . import views

app_name = "contatti"

urlpatterns = [
    path("", views.contatti, name="contatti"),
    path("grazie/", views.grazie, name="grazie"),
]
