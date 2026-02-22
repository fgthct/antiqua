from django.contrib import admin
from .models import Messaggio


@admin.register(Messaggio)
class MessaggioAdmin(admin.ModelAdmin):
    list_display = ["nome_completo", "email", "oggetto_riferimento", "stato", "ricevuto_il"]
    list_filter = ["stato", "ricevuto_il"]
    search_fields = ["nome", "cognome", "email", "messaggio"]
    list_editable = ["stato"]
    readonly_fields = ["nome", "cognome", "email", "telefono", "oggetto_riferimento",
                       "messaggio", "ricevuto_il", "ip_address"]
    fieldsets = (
        ("Mittente", {"fields": (("nome", "cognome"), "email", "telefono")}),
        ("Messaggio", {"fields": ("oggetto_riferimento", "messaggio")}),
        ("Gestione", {"fields": ("stato", "ricevuto_il", "ip_address")}),
    )
