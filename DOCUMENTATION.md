# 📚 Documentation Technique - Plateforme d'Inscription ENSEA

## 🎯 Vue d'ensemble

Plateforme web complète pour la gestion des inscriptions au concours d'entrée de l'École Nationale Supérieure d'Électronique et d'Applications (ENSEA) en Côte d'Ivoire.

## 🏗️ Architecture

### Stack Technique
- **Backend**: Django 5.2.8 (Python 3.13)
- **Base de données**: SQLite (développement) / PostgreSQL (production recommandée)
- **Frontend**: HTML5, CSS3 (Poppins font), JavaScript ES6+
- **PDF**: ReportLab 4.4.4
- **Images**: Pillow 12.0.0

### Structure du Projet
```
projet/
├── app/                    # Application principale
│   ├── models.py          # Modèles de données
│   ├── views.py           # Logique métier
│   ├── forms.py           # Formulaires Django
│   ├── urls.py            # Routes URL
│   ├── admin.py           # Interface d'administration
│   ├── static/app/        # Fichiers statiques
│   │   ├── style.css      # Styles CSS
│   │   ├── app.js         # JavaScript
│   │   └── ensea_logo.svg # Logo
│   └── templates/app/     # Templates HTML
├── media/                 # Fichiers uploadés
├── staticfiles/          # Fichiers statiques collectés
├── projet/               # Configuration Django
└── manage.py            # Script de gestion Django
```

## 📊 Modèles de Données

### Registration
Modèle principal pour les inscriptions des candidats.

**Champs:**
- `first_name` (CharField): Prénom du candidat
- `last_name` (CharField): Nom de famille
- `date_of_birth` (DateField): Date de naissance
- `email` (EmailField): Email de contact
- `phone` (CharField): Numéro de téléphone
- `address` (TextField): Adresse complète
- `concours` (CharField): Filière/concours choisi
- `other_info` (TextField): Informations complémentaires
- `photo` (ImageField): Photo d'identité
- `created_at` (DateTimeField): Date d'inscription

### Athlete
Modèle pour les sportifs de l'école (fonctionnalité existante).

## 🎨 Design System

### Palette de Couleurs
```css
--primary: #7dd3fc        /* Bleu clair principal */
--primary-light: #bae6fd  /* Bleu très clair */
--primary-dark: #0ea5e9   /* Bleu foncé */
--accent: #fed7aa         /* Orange pâle */
--accent-dark: #fdba74    /* Orange foncé */
--success: #86efac        /* Vert succès */
--muted: #64748b          /* Gris texte secondaire */
--text: #0c4a6e           /* Bleu foncé texte */
```

### Typographie
- **Police principale**: Poppins (Google Fonts)
- **Tailles**: 16px (base), 1.1-3.2rem (titres)
- **Poids**: 400 (normal), 600 (semi-bold), 700-800 (bold)

### Animations
- Transitions fluides (0.3-0.8s)
- Cubic-bezier pour effets élastiques
- Hover effects sur tous les éléments interactifs
- Animations au scroll (Intersection Observer)

## 🔐 Sécurité

### Mesures Implémentées
1. **CSRF Protection**: Tokens sur tous les formulaires
2. **Validation des données**: Côté serveur et client
3. **Upload sécurisé**: Validation des types de fichiers
4. **XSS Protection**: Échappement automatique des templates
5. **SQL Injection**: ORM Django (protection native)

### Recommandations Production
```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['votre-domaine.com']
SECRET_KEY = os.environ.get('SECRET_KEY')
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

## 📧 Système d'Email

### Configuration Développement
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Configuration Production (Gmail)
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre-email@gmail.com'
EMAIL_HOST_PASSWORD = 'mot-de-passe-application'
```

## 📄 Génération PDF

### Fonctionnalités
- Document multi-pages professionnel
- Tableaux formatés avec couleurs
- Logo et en-tête personnalisés
- 7 sections complètes:
  1. Informations personnelles
  2. Coordonnées
  3. Parcours académique
  4. Choix de filière
  5. Documents à fournir
  6. Informations importantes
  7. Engagement du candidat

### Envoi Automatique
- PDF généré à la soumission
- Envoyé par email au candidat
- Téléchargeable depuis la page de succès

## 🚀 Déploiement

### Prérequis
```bash
Python 3.9+
pip
virtualenv
```

### Installation
```bash
# Cloner le projet
cd projet

# Créer environnement virtuel
python -m venv env
.\env\Scripts\Activate.ps1  # Windows
source env/bin/activate      # Linux/Mac

# Installer dépendances
pip install -r requirements.txt

# Migrations
python manage.py makemigrations
python manage.py migrate

# Collecter fichiers statiques
python manage.py collectstatic

# Créer superutilisateur
python manage.py createsuperuser

# Lancer serveur
python manage.py runserver
```

### Variables d'Environnement
```bash
SECRET_KEY=votre-clé-secrète
DEBUG=False
DATABASE_URL=postgresql://user:pass@localhost/dbname
EMAIL_HOST_USER=email@example.com
EMAIL_HOST_PASSWORD=password
```

## 🧪 Tests

### Lancer les Tests
```bash
python manage.py test app
```

### Couverture
```bash
pip install coverage
coverage run --source='.' manage.py test app
coverage report
coverage html
```

## 📱 Pages Disponibles

1. **/** - Accueil avec hero et statistiques
2. **/about/** - À propos de l'école
3. **/programmes/** - Programmes de formation
4. **/vie-etudiante/** - Vie sur le campus
5. **/faq/** - Questions fréquentes
6. **/contact/** - Formulaire de contact
7. **/inscription/** - Formulaire d'inscription
8. **/inscription/success/<id>/** - Confirmation
9. **/dashboard/** - Espace candidat
10. **/resultats/** - Consultation résultats

## 🔧 Maintenance

### Logs
```bash
# Activer logging en production
LOGGING = {
    'version': 1,
    'handlers': {
        'file': {
            'class': 'logging.FileHandler',
            'filename': 'debug.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
        },
    },
}
```

### Backup Base de Données
```bash
python manage.py dumpdata > backup.json
python manage.py loaddata backup.json
```

## 📈 Performance

### Optimisations
- Fichiers statiques minifiés
- Images optimisées
- Lazy loading
- Cache navigateur
- Compression Gzip

### Métriques Cibles
- Temps de chargement: < 2s
- First Contentful Paint: < 1s
- Time to Interactive: < 3s

## 🤝 Contribution

### Standards de Code
- PEP 8 pour Python
- ESLint pour JavaScript
- Prettier pour formatage
- Commits conventionnels

### Workflow Git
```bash
git checkout -b feature/nouvelle-fonctionnalite
git commit -m "feat: ajouter nouvelle fonctionnalité"
git push origin feature/nouvelle-fonctionnalite
```

## 📞 Support

- **Email**: support@ensea.ci
- **Documentation**: https://docs.ensea.ci
- **Issues**: GitHub Issues

## 📝 Licence

© 2025 ENSEA - Tous droits réservés

---

**Version**: 2.0.0  
**Dernière mise à jour**: Novembre 2025  
**Auteur**: Équipe Développement ENSEA
