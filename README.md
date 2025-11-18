# Projet Inscription ENSEA

Ce projet Django contient une plateforme complète pour l'inscription des candidats aux concours de l'ENSEA (Côte d'Ivoire).

## 🎉 Nouvelles fonctionnalités

### Design moderne
- 🎨 Palette de couleurs professionnelle (bleu ENSEA, orange accent)
- 📱 Interface responsive et mobile-friendly
- ✨ Animations et transitions fluides
- 🖌️ Typographie moderne avec Inter font

### Nouveaux templates
1. **Page d'accueil** (`/`) - Hero section avec statistiques
2. **Programmes** (`/programmes/`) - Présentation des formations
3. **FAQ** (`/faq/`) - Questions fréquentes
4. **Résultats** (`/resultats/`) - Consultation des résultats
5. **Dashboard** (`/dashboard/`) - Espace candidat personnalisé
6. **Inscription** (`/inscription/`) - Formulaire amélioré
7. **Succès** - Page de confirmation moderne

### Fonctionnalités existantes
- Modèle `Registration` pour stocker les informations du candidat et la photo
- Formulaire d'inscription avec validation
- Génération PDF (avec photo) via `reportlab`
- Envoi automatique par email

## 🚀 Installation (Windows, PowerShell)

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Accédez à l'application : http://127.0.0.1:8000/

Email:

- **Backend par défaut:** Le projet utilise le backend console pour les emails en développement (`EMAIL_BACKEND='django.core.mail.backends.console.EmailBackend'`). Les emails envoyés (avec la fiche PDF jointe) apparaîtront dans la sortie console du serveur.

- **Envoi réel via SMTP:** Pour envoyer de vrais emails en production ou lors de tests réels, configurez les variables d'environnement suivantes avant de démarrer le serveur (ou modifiez `projet/settings.py`):

  - `EMAIL_BACKEND` (ex: `django.core.mail.backends.smtp.EmailBackend`)
  - `EMAIL_HOST` (ex: `smtp.gmail.com`)
  - `EMAIL_PORT` (ex: `587`)
  - `EMAIL_HOST_USER` (votre login SMTP)
  - `EMAIL_HOST_PASSWORD` (votre mot de passe SMTP)
  - `EMAIL_USE_TLS` (True/False)
  - `DEFAULT_FROM_EMAIL` (adresse expéditrice par défaut)

  Exemple (PowerShell):

  ```powershell
  $env:EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend';
  $env:EMAIL_HOST = 'smtp.example.com';
  $env:EMAIL_PORT = '587';
  $env:EMAIL_HOST_USER = 'user@example.com';
  $env:EMAIL_HOST_PASSWORD = 'supersecret';
  $env:EMAIL_USE_TLS = 'True';
  $env:DEFAULT_FROM_EMAIL = 'no-reply@example.com';
  python manage.py runserver
  ```

  Accès à la base SQLite sans l'exécutable `sqlite3` :

  Vous pouvez utiliser la nouvelle commande de gestion `pydbshell` fournie dans le projet pour interagir avec la base via Python :

  ```powershell
  .\env\Scripts\python.exe manage.py pydbshell
  # En entrée interactive, tapez .tables, .schema <table>, SQL ou .exit

  # Exemple non-interactif (ici on pipe des commandes) :
  $cmd = '.tables`n.schema app_athlete'; $cmd | .\env\Scripts\python.exe manage.py pydbshell
  ```

  Cette commande fonctionne même si `sqlite3.exe` n'est pas installé sur la machine.
