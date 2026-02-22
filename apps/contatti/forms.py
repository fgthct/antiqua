from django import forms
from .models import Messaggio

_input_class = (
        "w-full px-4 py-3 rounded-lg border border-stone-300 "
        "bg-white text-stone-800 placeholder-stone-400 "
        "focus:outline-none focus:ring-2 focus:ring-amber-500 focus:border-transparent "
        "transition duration-200"
    )
_textarea_class = (
        "w-full px-4 py-3 rounded-lg border border-stone-300 "
        "bg-white text-stone-800 placeholder-stone-400 "
        "focus:outline-none focus:ring-2 focus:ring-amber-500 focus:border-transparent "
        "transition duration-200 resize-none"
    )

class ContattoForm(forms.ModelForm):
    """
    Form di contatto con stile Tailwind applicato via widget attrs.
    """
   

    class Meta:
        model = Messaggio
        fields = ["nome", "cognome", "email", "telefono", "oggetto_riferimento", "messaggio"]
        widgets = {
            "nome": forms.TextInput(attrs={
                "class": _input_class,
                "placeholder": "Mario",
                "autocomplete": "given-name",
            }),
            "cognome": forms.TextInput(attrs={
                "class": _input_class,
                "placeholder": "Rossi",
                "autocomplete": "family-name",
            }),
            "email": forms.EmailInput(attrs={
                "class": _input_class,
                "placeholder": "mario.rossi@email.com",
                "autocomplete": "email",
            }),
            "telefono": forms.TextInput(attrs={
                "class": _input_class,
                "placeholder": "+39 000 000 0000",
                "autocomplete": "tel",
            }),
            "oggetto_riferimento": forms.TextInput(attrs={
                "class": _input_class,
                "placeholder": "Es: 'Erbario del 1750' o lascia vuoto",
            }),
            "messaggio": forms.Textarea(attrs={
                "class": _textarea_class,
                "placeholder": "Scrivi qui la tua richiesta...",
                "rows": 6,
            }),
        }
        labels = {
            "nome": "Nome *",
            "cognome": "Cognome *",
            "email": "Email *",
            "telefono": "Telefono",
            "oggetto_riferimento": "Riguardo a",
            "messaggio": "Messaggio *",
        }
