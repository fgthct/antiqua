from django.views.generic import ListView, DetailView
from django.conf import settings
from .models import Oggetto, Categoria, Periodo
from .filters import OggettoFilter


class CatalogoListView(ListView):
    model = Oggetto
    template_name = "catalogo/lista.html"
    context_object_name = "oggetti"

    def get_paginate_by(self, queryset):
        return getattr(settings, "CATALOGO_ITEMS_PER_PAGE", 12)

    def get_queryset(self):
        qs = Oggetto.objects.filter(pubblicato=True).prefetch_related("foto").select_related(
            "categoria", "periodo"
        )
        self.filterset = OggettoFilter(self.request.GET, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["filterset"] = self.filterset
        ctx["categorie"] = Categoria.objects.all()
        ctx["periodi"] = Periodo.objects.all()
        ctx["totale_risultati"] = self.filterset.qs.count()
        ctx["tipi"] = Oggetto.TIPO
        ctx["stati"] = Oggetto.STATO_CONSERVAZIONE
        # Mantieni i parametri GET per la paginazione
        query_params = self.request.GET.copy()
        query_params.pop("page", None)
        ctx["query_params"] = query_params.urlencode()
        return ctx


class OggettoDetailView(DetailView):
    model = Oggetto
    template_name = "catalogo/dettaglio.html"
    context_object_name = "oggetto"

    def get_queryset(self):
        return (
            Oggetto.objects.filter(pubblicato=True)
            .prefetch_related("foto")
            .select_related("categoria", "periodo")
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # Oggetti correlati (stessa categoria, escludi corrente)
        if self.object.categoria:
            ctx["correlati"] = (
                Oggetto.objects.filter(
                    categoria=self.object.categoria,
                    pubblicato=True
                )
                .exclude(pk=self.object.pk)
                .prefetch_related("foto")[:4]
            )
        else:
            ctx["correlati"] = []
        return ctx
