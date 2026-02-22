from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Categoria(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    slug = models.SlugField(unique=True, blank=True)
    descrizione = models.TextField(blank=True, verbose_name="Descrizione")
    icona = models.CharField(
        max_length=50, blank=True,
        help_text="Nome icona Heroicons es: 'book-open', 'cube'"
    )
    ordine = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorie"
        ordering = ["ordine", "nome"]

    def __str__(self):
        return self.nome

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("catalogo:lista") + f"?categoria={self.pk}"


class Periodo(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome periodo")
    slug = models.SlugField(unique=True, blank=True)
    descrizione = models.TextField(blank=True)
    ordine = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Periodo storico"
        verbose_name_plural = "Periodi storici"
        ordering = ["ordine", "nome"]

    def __str__(self):
        return self.nome

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)


class Oggetto(models.Model):

    STATO_CONSERVAZIONE = [
        ("eccellente", "Eccellente"),
        ("ottimo", "Ottimo"),
        ("buono", "Buono"),
        ("discreto", "Discreto"),
        ("da_restauro", "Da restauro"),
    ]

    TIPO = [
        ("libro", "Libro Antico"),
        ("manoscritto", "Manoscritto"),
        ("stampa", "Stampa / Incisione"),
        ("oggetto", "Oggetto d'Antiquariato"),
        ("documento", "Documento Storico"),
        ("altro", "Altro"),
    ]

    # ── Identificazione ───────────────────────────────────────────────
    titolo = models.CharField(max_length=255, verbose_name="Titolo / Nome")
    slug = models.SlugField(max_length=280, unique=True, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO, default="oggetto", verbose_name="Tipo")
    categoria = models.ForeignKey(
        Categoria, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="oggetti", verbose_name="Categoria"
    )

    # ── Dettagli storici ──────────────────────────────────────────────
    autore = models.CharField(max_length=255, blank=True, verbose_name="Autore / Artigiano")
    editore_produttore = models.CharField(max_length=255, blank=True, verbose_name="Editore / Produttore")
    anno_circa = models.CharField(
        max_length=50, blank=True, verbose_name="Anno / Epoca",
        help_text="Es: '1850', 'circa 1780', 'XVIII sec.'"
    )
    periodo = models.ForeignKey(
        Periodo, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="oggetti", verbose_name="Periodo storico"
    )
    provenienza = models.CharField(max_length=255, blank=True, verbose_name="Provenienza")
    lingua = models.CharField(max_length=100, blank=True, verbose_name="Lingua (per libri)")

    # ── Descrizione ───────────────────────────────────────────────────
    descrizione_breve = models.CharField(
        max_length=300, verbose_name="Descrizione breve",
        help_text="Usata nelle anteprime (max 300 caratteri)"
    )
    descrizione = models.TextField(verbose_name="Descrizione completa")
    note_conservazione = models.TextField(blank=True, verbose_name="Note sullo stato")
    stato_conservazione = models.CharField(
        max_length=20, choices=STATO_CONSERVAZIONE,
        default="buono", verbose_name="Stato di conservazione"
    )

    # ── Dimensioni / Fisiche ──────────────────────────────────────────
    dimensioni = models.CharField(max_length=100, blank=True, verbose_name="Dimensioni", help_text="Es: 30×22×5 cm")
    peso = models.CharField(max_length=50, blank=True, verbose_name="Peso")
    materiale = models.CharField(max_length=255, blank=True, verbose_name="Materiale / Supporto")

    # ── Visibilità ────────────────────────────────────────────────────
    in_evidenza = models.BooleanField(default=False, verbose_name="In evidenza")
    pubblicato = models.BooleanField(default=True, verbose_name="Pubblicato")
    disponibile = models.BooleanField(default=True, verbose_name="Disponibile")

    # ── Metadata ──────────────────────────────────────────────────────
    creato_il = models.DateTimeField(auto_now_add=True)
    aggiornato_il = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Oggetto"
        verbose_name_plural = "Oggetti"
        ordering = ["-creato_il"]

    def __str__(self):
        return self.titolo

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.titolo)
            slug = base_slug
            n = 1
            while Oggetto.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("catalogo:dettaglio", kwargs={"slug": self.slug})

    @property
    def foto_principale(self):
        return self.foto.filter(principale=True).first() or self.foto.first()

    def get_stato_badge_class(self):
        classi = {
            "eccellente": "bg-emerald-100 text-emerald-800",
            "ottimo": "bg-green-100 text-green-800",
            "buono": "bg-blue-100 text-blue-800",
            "discreto": "bg-yellow-100 text-yellow-800",
            "da_restauro": "bg-red-100 text-red-800",
        }
        return classi.get(self.stato_conservazione, "bg-gray-100 text-gray-800")


class FotoOggetto(models.Model):
    oggetto = models.ForeignKey(
        Oggetto, on_delete=models.CASCADE, related_name="foto"
    )
    immagine = models.ImageField(
        upload_to="catalogo/%Y/%m/",
        verbose_name="Immagine"
    )
    didascalia = models.CharField(max_length=255, blank=True, verbose_name="Didascalia")
    principale = models.BooleanField(default=False, verbose_name="Foto principale")
    ordine = models.PositiveIntegerField(default=0, verbose_name="Ordine")

    class Meta:
        verbose_name = "Foto"
        verbose_name_plural = "Foto"
        ordering = ["-principale", "ordine"]

    def __str__(self):
        return f"Foto {self.ordine} — {self.oggetto.titolo}"
