def sito_info(request):
    """
    Variabili globali disponibili in tutti i template.
    """
    return {
        "SITO_NOME": "Antiqua",
        "SITO_TAGLINE": "Libri antichi e oggetti d'antiquariato",
        "SITO_EMAIL": "info@antiqua.it",
        "SITO_TELEFONO": "+39 346 665 8370",
        "SITO_INDIRIZZO": "Via Mulino a vento 17, Catania",
    }
