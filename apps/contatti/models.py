from django.db import models


class Messaggio(models.Model):
    STATO = [
        ("nuovo", "Nuovo"),
        ("letto", "Letto"),
        ("risposto", "Risposto"),
        ("archiviato", "Archiviato"),
    ]

    nome = models.CharField(max_length=100, verbose_name="Nome")
    cognome = models.CharField(max_length=100, verbose_name="Cognome")
    email = models.EmailField(verbose_name="Email")
    telefono = models.CharField(max_length=20, blank=True, verbose_name="Telefono")
    oggetto_riferimento = models.CharField(
        max_length=255, blank=True,
        verbose_name="Oggetto di riferimento",
        help_text="Eventuale pezzo del catalogo su cui si chiede informazioni"
    )
    messaggio = models.TextField(verbose_name="Messaggio")
    stato = models.CharField(max_length=20, choices=STATO, default="nuovo")
    ricevuto_il = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        verbose_name = "Messaggio"
        verbose_name_plural = "Messaggi"
        ordering = ["-ricevuto_il"]

    def __str__(self):
        return f"{self.nome} {self.cognome} — {self.ricevuto_il:%d/%m/%Y}"

    @property
    def nome_completo(self):
        return f"{self.nome} {self.cognome}"
