# 📖 Guide d'Utilisation - Plateforme ENSEA

## 🎯 Pour les Candidats

### 1. S'inscrire au Concours

#### Étape 1: Accéder au formulaire
- Visitez https://ensea.ci
- Cliquez sur "S'inscrire" dans le menu

#### Étape 2: Remplir le formulaire
**Informations requises:**
- ✅ Prénom et Nom
- ✅ Date de naissance
- ✅ Email (unique)
- ✅ Téléphone (format: +225 XXXXXXXXXX)
- ✅ Adresse complète
- ✅ Filière choisie
- ✅ Photo d'identité (JPG/PNG, max 2MB)
- ✅ Acceptation des conditions

#### Étape 3: Validation
- Vérifiez toutes les informations
- Cliquez sur "Valider mon inscription"
- Vous recevrez un email de confirmation

#### Étape 4: Télécharger votre fiche
- Sur la page de succès, téléchargez votre fiche PDF
- Conservez-la précieusement
- Votre numéro: ENSEA-2025-XXXXXX

### 2. Consulter les Résultats

#### Accès
- Menu "Résultats"
- Entrez votre numéro de candidat
- Entrez votre nom de famille

#### Informations disponibles
- Statut (Admis/Non admis)
- Note finale
- Rang
- Filière attribuée

### 3. Espace Candidat (Dashboard)

#### Fonctionnalités
- 📊 Suivi de votre dossier
- 📎 Documents à fournir
- 📅 Calendrier des épreuves
- 🔔 Notifications importantes
- 📥 Téléchargement convocation

## 👨‍💼 Pour les Administrateurs

### 1. Accès à l'Administration

#### Connexion
```
URL: https://ensea.ci/admin/
Identifiants: Fournis par le service IT
```

### 2. Gestion des Inscriptions

#### Tableau de bord
- **Liste complète** des inscriptions
- **Filtres** par statut, concours, date
- **Recherche** par nom, email, téléphone
- **Tri** par colonne

#### Actions disponibles
1. **Valider** une inscription
   - Sélectionner les inscriptions
   - Actions → "Valider les inscriptions sélectionnées"

2. **Rejeter** une inscription
   - Sélectionner les inscriptions
   - Actions → "Rejeter les inscriptions sélectionnées"

3. **Exporter** en CSV
   - Sélectionner les inscriptions
   - Actions → "Exporter en CSV"
   - Fichier téléchargé automatiquement

#### Détails d'une inscription
- Cliquer sur le numéro d'inscription
- Voir toutes les informations
- Modifier si nécessaire
- Voir la photo uploadée

### 3. Statistiques

#### Métriques disponibles
- Nombre total d'inscriptions
- Répartition par filière
- Évolution par jour/semaine
- Taux de validation

### 4. Communication

#### Envoi d'emails
- Email automatique à l'inscription
- Email de validation/rejet
- Email de convocation

## 🔧 Fonctionnalités Avancées

### 1. Recherche Avancée

#### Critères multiples
```
Nom: Kouassi
Filière: Informatique
Statut: Validé
Date: 01/01/2025 - 31/12/2025
```

### 2. Export de Données

#### Formats disponibles
- **CSV**: Pour Excel/Google Sheets
- **PDF**: Rapport complet
- **JSON**: Pour intégrations

### 3. Notifications

#### Types de notifications
- 📧 Email de confirmation
- 📧 Email de validation
- 📧 Email de convocation
- 📧 Email de résultats

## ❓ FAQ Technique

### Q: Comment réinitialiser un mot de passe admin?
```bash
python manage.py changepassword admin
```

### Q: Comment sauvegarder la base de données?
```bash
python manage.py dumpdata > backup.json
```

### Q: Comment restaurer une sauvegarde?
```bash
python manage.py loaddata backup.json
```

### Q: Comment voir les logs?
```bash
# Fichier: debug.log
tail -f debug.log
```

### Q: Comment nettoyer les anciennes inscriptions?
```python
# Dans le shell Django
python manage.py shell
>>> from app.models import Registration
>>> Registration.objects.filter(created_at__lt='2024-01-01').delete()
```

## 🚨 Résolution de Problèmes

### Problème: Email non reçu
**Solutions:**
1. Vérifier les spams
2. Vérifier la configuration SMTP
3. Vérifier les logs serveur

### Problème: Photo non uploadée
**Solutions:**
1. Vérifier la taille (max 2MB)
2. Vérifier le format (JPG/PNG)
3. Vérifier les permissions du dossier media/

### Problème: Formulaire ne se soumet pas
**Solutions:**
1. Vérifier tous les champs requis
2. Vérifier le format du téléphone
3. Vérifier l'unicité de l'email
4. Accepter les conditions

## 📞 Support

### Contact
- **Email**: support@ensea.ci
- **Téléphone**: +225 XX XX XX XX XX
- **Horaires**: Lun-Ven 8h-17h

### Documentation
- Guide technique: DOCUMENTATION.md
- API: /api/docs/
- Changelog: CHANGELOG.md

---

**Version**: 2.0.0  
**Dernière mise à jour**: Novembre 2025
