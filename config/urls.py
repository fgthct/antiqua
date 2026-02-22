from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls", namespace="core")),
    path("catalogo/", include("apps.catalogo.urls", namespace="catalogo")),
    path("contatti/", include("apps.contatti.urls", namespace="contatti")),
    path("__reload__/", include("django_browser_reload.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Personalizzazione Admin
admin.site.site_header = "Antiqua — Gestione Collezione"
admin.site.site_title = "Antiqua Admin"
admin.site.index_title = "Pannello di controllo"
