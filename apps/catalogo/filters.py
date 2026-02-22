import django_filters
from django.db.models import Q
from .models import Oggetto, Categoria, Periodo


class OggettoFilter(django_filters.FilterSet):
    q = django_filters.CharFilter(
        method="cerca_testo",
        label="Cerca"
    )
    tipo = django_filters.ChoiceFilter(
        choices=[("", "Tutti i tipi")] + list(Oggetto.TIPO),
        empty_label=None,
        label="Tipo"
    )
    categoria = django_filters.ModelChoiceFilter(
        queryset=Categoria.objects.all(),
        empty_label="Tutte le categorie",
        label="Categoria"
    )
    periodo = django_filters.ModelChoiceFilter(
        queryset=Periodo.objects.all(),
        empty_label="Tutti i periodi",
        label="Periodo"
    )
    stato_conservazione = django_filters.ChoiceFilter(
        choices=[("", "Qualsiasi stato")] + list(Oggetto.STATO_CONSERVAZIONE),
        empty_label=None,
        label="Conservazione"
    )
    disponibile = django_filters.BooleanFilter(label="Solo disponibili")

    class Meta:
        model = Oggetto
        fields = ["tipo", "categoria", "periodo", "stato_conservazione"]

    def cerca_testo(self, queryset, name, value):
        if not value:
            return queryset
        return queryset.filter(
            Q(titolo__icontains=value) |
            Q(autore__icontains=value) |
            Q(editore_produttore__icontains=value) |
            Q(descrizione__icontains=value) |
            Q(provenienza__icontains=value) |
            Q(anno_circa__icontains=value)
        )
