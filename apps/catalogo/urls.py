from django.urls import path
from . import views

app_name = "catalogo"

urlpatterns = [
    path("", views.CatalogoListView.as_view(), name="lista"),
    path("<slug:slug>/", views.OggettoDetailView.as_view(), name="dettaglio"),
]
