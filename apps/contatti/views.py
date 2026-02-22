from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContattoForm
from .models import Messaggio


def contatti(request):
    form = ContattoForm()

    if request.method == "POST":
        form = ContattoForm(request.POST)
        if form.is_valid():
            # Salva il messaggio nel DB
            msg = form.save(commit=False)
            x_forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
            if x_forwarded:
                msg.ip_address = x_forwarded.split(",")[0]
            else:
                msg.ip_address = request.META.get("REMOTE_ADDR")
            msg.save()

            # Notifica email al proprietario
            try:
                send_mail(
                    subject=f"[Antiqua] Nuovo messaggio da {msg.nome_completo}",
                    message=(
                        f"Hai ricevuto un nuovo messaggio dal sito Antiqua.\n\n"
                        f"Da: {msg.nome_completo}\n"
                        f"Email: {msg.email}\n"
                        f"Telefono: {msg.telefono or '—'}\n"
                        f"Riguardo a: {msg.oggetto_riferimento or '—'}\n\n"
                        f"Messaggio:\n{msg.messaggio}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=True,
                )
            except Exception:
                pass  # L'email non blocca l'invio del form

            messages.success(
                request,
                "Grazie! Il tuo messaggio è stato inviato. "
                "Ti risponderemo al più presto."
            )
            return redirect("contatti:grazie")

    return render(request, "contatti/contatti.html", {"form": form})


def grazie(request):
    return render(request, "contatti/grazie.html")
