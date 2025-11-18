from django.db import models

class Athlete(models.Model):
    name = models.CharField(max_length=100)
    sport = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name


class Registration(models.Model):
    """Modèle pour les inscriptions au concours ENSEA"""
    
    CONCOURS_CHOICES = [
        ('AS', 'Analyste Statisticien'),
        ('IS', 'Ingénieur Statisticien'),
        ('M1', 'Master 1'),
        ('M2', 'Master 2'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'En attente'),
        ('VALIDATED', 'Validé'),
        ('REJECTED', 'Rejeté'),
    ]
    
    first_name = models.CharField(max_length=100, verbose_name="Prénom")
    last_name = models.CharField(max_length=100, verbose_name="Nom")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="Date de naissance")
    place_of_birth = models.CharField(max_length=100, blank=True, verbose_name="Lieu de naissance")
    nationality = models.CharField(max_length=50, default='Ivoirienne', verbose_name="Nationalité")
    gender = models.CharField(max_length=10, choices=[('M', 'Masculin'), ('F', 'Féminin')], blank=True, verbose_name="Sexe")
    email = models.EmailField(unique=True, verbose_name="Email")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Téléphone")
    address = models.TextField(blank=True, verbose_name="Adresse")
    city = models.CharField(max_length=100, default='Abidjan', verbose_name="Ville")
    postal_code = models.CharField(max_length=20, blank=True, verbose_name="Code postal")
    emergency_contact = models.CharField(max_length=100, blank=True, verbose_name="Contact d'urgence")
    emergency_phone = models.CharField(max_length=50, blank=True, verbose_name="Téléphone d'urgence")
    bac_series = models.CharField(max_length=10, blank=True, verbose_name="Série du Bac")
    bac_year = models.IntegerField(null=True, blank=True, verbose_name="Année du Bac")
    bac_school = models.CharField(max_length=200, blank=True, verbose_name="Établissement du Bac")
    bac_mention = models.CharField(max_length=50, blank=True, verbose_name="Mention du Bac")
    concours = models.CharField(max_length=200, help_text='Nom du concours', verbose_name="Concours")
    other_info = models.TextField(blank=True, verbose_name="Informations complémentaires")
    photo = models.ImageField(upload_to='photos/%Y/%m/', null=True, blank=True, verbose_name="Photo")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING', verbose_name="Statut")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'inscription")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Inscription"
        verbose_name_plural = "Inscriptions"
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['email']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f"{self.last_name} {self.first_name} - {self.get_status_display()}"
    
    def get_full_name(self):
        """Retourne le nom complet du candidat"""
        return f"{self.first_name} {self.last_name}"
    
    def get_registration_number(self):
        """Génère un numéro d'inscription unique"""
        if self.pk:
            return f"ENSEA-2025-{self.pk:06d}"
        return "Non attribué"
    
    def is_complete(self):
        """Vérifie si le dossier est complet"""
        return all([self.first_name, self.last_name, self.email, self.phone, self.photo])
    
    def save(self, *args, **kwargs):
        """Surcharge pour normaliser les données"""
        self.first_name = self.first_name.strip().title()
        self.last_name = self.last_name.strip().upper()
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)
