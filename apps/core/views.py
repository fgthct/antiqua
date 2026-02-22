from django.shortcuts import render
from apps.catalogo.models import Oggetto


def homepage(request):
    in_evidenza = Oggetto.objects.filter(
        pubblicato=True, in_evidenza=True
    ).prefetch_related("foto")[:6]

    ultimi_arrivi = Oggetto.objects.filter(
        pubblicato=True
    ).prefetch_related("foto").order_by("-creato_il")[:4]

    return render(request, "core/homepage.html", {
        "in_evidenza": in_evidenza,
        "ultimi_arrivi": ultimi_arrivi,
    })


def chi_siamo(request):
    return render(request, "core/chi_siamo.html")
