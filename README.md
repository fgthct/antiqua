# 🏛️ Antiqua — Guida Completa

Sito vetrina per libri antichi e oggetti d'antiquariato.
Stack: **Django 5.x + Tailwind CSS + MySQL (PythonAnywhere)**

---

## 📁 Struttura del Progetto

```
antiqua/
├── config/                  # Configurazione Django
│   ├── settings/
│   │   ├── base.py          # Settings condivisi
│   │   ├── development.py   # SQLite, DEBUG=True
│   │   └── production.py    # MySQL, DEBUG=False
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── core/                # Homepage, Chi siamo
│   ├── catalogo/            # Oggetti, foto, filtri
│   └── contatti/            # Form contatto, messaggi
├── templates/               # Template HTML + Tailwind
├── theme/                   # App Tailwind CSS
├── static/                  # File statici sorgente
├── requirements/
│   ├── base.txt
│   ├── development.txt      # + nessun extra
│   └── production.txt       # + mysqlclient
└── .env.example             # Template variabili d'ambiente
```

---

## 🖥️ Setup Sviluppo Locale

### 1. Crea virtualenv e installa dipendenze

```bash
python -m venv venv
source venv/bin/activate          # Linux/Mac
# venv\Scripts\activate           # Windows

pip install -r requirements/development.txt
```

### 2. Configura le variabili d'ambiente

```bash
cp .env.example .env
# Modifica .env con un editor:
# - Genera SECRET_KEY sicura (vedi sotto)
# - Lascia le impostazioni DB commentate (usa SQLite)
```

**Genera una SECRET_KEY sicura:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 3. Installa Tailwind CSS

```bash
python manage.py tailwind install
```

### 4. Applica le migrazioni

```bash
python manage.py migrate
```

### 5. Crea il superuser admin

```bash
python manage.py createsuperuser
```

### 6. Popola il database con dati di esempio (opzionale)

```bash
python manage.py loaddata fixtures/esempio.json   # se presente
```

### 7. Avvia il server (due terminali)

**Terminale 1 — Django:**
```bash
python manage.py runserver
```

**Terminale 2 — Tailwind (watch mode):**
```bash
python manage.py tailwind start
```

Visita: http://127.0.0.1:8000
Admin: http://127.0.0.1:8000/admin

---

## 🌐 Acquisto Dominio

### Registrar consigliati (prezzi per dominio .it ~10€/anno)

| Registrar | Prezzo .it | Note |
|-----------|-----------|------|
| **Namecheap** | ~8$/anno | Interfaccia semplice, DNS gratuito |
| **Aruba** | ~5€/anno | Italiano, supporto in IT |
| **Register.it** | ~10€/anno | Storico italiano |
| **Cloudflare** | ~9$/anno | A costo, CDN gratuita inclusa |

### Passaggi su Namecheap (esempio)
1. Vai su **namecheap.com** → cerca il dominio (es. `antiqua.it`)
2. Acquista il dominio (scegli registrazione 2 anni per convenienza)
3. Vai su **Dashboard → Manage → Advanced DNS**
4. Aggiungi un record CNAME:
   - **Host:** `www`
   - **Value:** `tuousername.pythonanywhere.com`
5. Aggiungi record A per il dominio nudo:
   - **Host:** `@`
   - **Value:** IP di PythonAnywhere (vedi sezione deploy)

> **Consiglio:** Se usi Cloudflare come DNS (anche con dominio acquistato altrove),
> ottieni CDN + HTTPS automatico + protezione DDoS gratuitamente.

---

## 🚀 Deploy su PythonAnywhere

### Step 1 — Registrati su PythonAnywhere

1. Vai su **pythonanywhere.com** → Signup → piano **Hacker** ($5/mese)
   - Supporta dominio personalizzato
   - 1 web app, MySQL incluso
2. Il tuo username sarà parte dell'URL: `tuousername.pythonanywhere.com`

### Step 2 — Carica il codice

**Opzione A — Git (consigliata):**
```bash
# Su PythonAnywhere → Bash console:
git clone https://github.com/tuoaccount/antiqua.git
cd antiqua
```

**Opzione B — Upload ZIP:**
- Dashboard → Files → Upload il progetto zippato

### Step 3 — Crea il virtualenv su PythonAnywhere

```bash
# Nella console Bash di PythonAnywhere:
mkvirtualenv antiqua --python=/usr/bin/python3.12
workon antiqua
pip install -r requirements/production.txt
```

### Step 4 — Crea il database MySQL

1. Dashboard PythonAnywhere → **Databases** tab
2. Clicca **Create a database** → nome: `antiqua`
3. Prendi nota di:
   - Username: `tuousername`
   - Password: quella che hai impostato
   - Host: `tuousername.mysql.pythonanywhere-services.com`
   - Database: `tuousername$antiqua`

### Step 5 — Configura il file .env su PythonAnywhere

```bash
# Nella console Bash:
cd ~/antiqua
cp .env.example .env
nano .env
```

Compila `.env` con:
```ini
SECRET_KEY=chiave-segreta-molto-lunga-generata
DEBUG=False
ALLOWED_HOSTS=tuousername.pythonanywhere.com,www.tuodominio.it,tuodominio.it

DB_NAME=tuousername$antiqua
DB_USER=tuousername
DB_PASSWORD=password_mysql_creata
DB_HOST=tuousername.mysql.pythonanywhere-services.com
DB_PORT=3306

CONTACT_EMAIL=info@tuodominio.it
```

### Step 6 — Migrazione e file statici

```bash
# Nella console Bash (con virtualenv attivo):
cd ~/antiqua
python manage.py migrate --settings=config.settings.production
python manage.py collectstatic --settings=config.settings.production --no-input
python manage.py createsuperuser --settings=config.settings.production

# Build Tailwind CSS per produzione:
python manage.py tailwind build --settings=config.settings.production
```

### Step 7 — Configura la Web App

1. Dashboard → **Web** tab → **Add a new web app**
2. Scegli: **Manual configuration** → **Python 3.12**
3. Compila i campi:
   - **Source code:** `/home/tuousername/antiqua`
   - **Virtualenv:** `/home/tuousername/.virtualenvs/antiqua`
4. Clicca **WSGI configuration file** e sostituisci tutto con:

```python
import os
import sys

path = '/home/tuousername/antiqua'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings.production'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

5. **Static files** — aggiungi:
   - URL: `/static/` → Directory: `/home/tuousername/antiqua/staticfiles`
   - URL: `/media/` → Directory: `/home/tuousername/antiqua/media`

6. Clicca **Reload** (il pulsante verde in cima)

### Step 8 — Dominio personalizzato (piano Hacker)

1. Dashboard → Web → **Domain** → inserisci `www.tuodominio.it`
2. Vai sul tuo DNS registrar e punta il dominio su PythonAnywhere
3. Su PythonAnywhere → **HTTPS** → Force HTTPS: ON

---

## 🔄 Aggiornamenti al sito

```bash
# Su PythonAnywhere (console Bash):
cd ~/antiqua
git pull                                    # se usi Git
python manage.py migrate --settings=config.settings.production
python manage.py collectstatic --settings=config.settings.production --no-input
```
Poi premi **Reload** nella dashboard Web.

---

## ⚙️ Personalizzazione

### Modifica le info di contatto
Edita `apps/core/context_processors.py`:
```python
return {
    "SITO_NOME": "Antiqua",
    "SITO_TAGLINE": "Libri antichi e oggetti d'antiquariato",
    "SITO_EMAIL": "info@tuodominio.it",
    "SITO_TELEFONO": "+39 XXX XXX XXXX",
    "SITO_INDIRIZZO": "Via Roma 1, Milano",
}
```

### Aggiungere oggetti al catalogo
1. Vai su `/admin/`
2. **Catalogo → Categorie**: crea le categorie (es. Botanica, Arte, Storia)
3. **Catalogo → Periodi storici**: crea i periodi (es. XVIII secolo, Art Nouveau)
4. **Catalogo → Oggetti**: aggiungi i pezzi con foto

---

## 📝 Comandi utili

```bash
# Sviluppo locale
python manage.py runserver
python manage.py tailwind start        # terminale separato

# Produzione
python manage.py migrate --settings=config.settings.production
python manage.py collectstatic --settings=config.settings.production
python manage.py tailwind build        # compila CSS per prod

# Django shell
python manage.py shell
```
