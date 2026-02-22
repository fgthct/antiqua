from django.contrib import admin
from django.utils.html import format_html
from .models import Oggetto, FotoOggetto, Categoria, Periodo


class FotoInline(admin.TabularInline):
    model = FotoOggetto
    extra = 3
    fields = ["immagine", "principale", "ordine", "didascalia", "anteprima"]
    readonly_fields = ["anteprima"]

    def anteprima(self, obj):
        if obj.immagine:
            return format_html(
                '<img src="{}" style="height:60px; border-radius:6px; object-fit:cover;" />',
                obj.immagine.url
            )
        return "—"
    anteprima.short_description = "Anteprima"


@admin.register(Oggetto)
class OggettoAdmin(admin.ModelAdmin):
    list_display = [
        "anteprima_foto", "titolo", "tipo", "categoria", "anno_circa",
        "stato_conservazione", "disponibile", "in_evidenza", "pubblicato",
    ]
    list_display_links = ["anteprima_foto", "titolo"]
    list_filter = [
        "tipo", "categoria", "periodo",
        "stato_conservazione", "disponibile",
        "in_evidenza", "pubblicato"
    ]
    search_fields = ["titolo", "autore", "descrizione", "provenienza", "anno_circa"]
    list_editable = ["disponibile", "in_evidenza", "pubblicato"]
    prepopulated_fields = {"slug": ["titolo"]}
    inlines = [FotoInline]
    save_on_top = True

    fieldsets = (
        ("Identificazione", {
            "fields": (
                ("titolo", "slug"),
                ("tipo", "categoria"),
                ("in_evidenza", "pubblicato", "disponibile"),
            )
        }),
        ("Dettagli Storici", {
            "fields": (
                ("autore", "editore_produttore"),
                ("anno_circa", "periodo"),
                ("provenienza", "lingua"),
            )
        }),
        ("Descrizione", {
            "fields": (
                "descrizione_breve",
                "descrizione",
                ("stato_conservazione", "note_conservazione"),
            )
        }),
        ("Caratteristiche Fisiche", {
            "fields": (("dimensioni", "peso", "materiale"),),
            "classes": ("collapse",),
        }),
    )

    def anteprima_foto(self, obj):
        foto = obj.foto_principale
        if foto:
            return format_html(
                '<img src="{}" style="height:48px; width:48px; object-fit:cover; border-radius:6px;" />',
                foto.immagine.url
            )
        return format_html('<span style="color:#ccc;">—</span>')
    anteprima_foto.short_description = ""


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "slug", "icona", "ordine"]
    list_editable = ["ordine"]
    prepopulated_fields = {"slug": ["nome"]}


@admin.register(Periodo)
class PeriodoAdmin(admin.ModelAdmin):
    list_display = ["nome", "slug", "ordine"]
    list_editable = ["ordine"]
    prepopulated_fields = {"slug": ["nome"]}
