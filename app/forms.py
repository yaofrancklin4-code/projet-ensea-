from django import forms
from .models import Registration
from django.core.exceptions import ValidationError
import re

class RegistrationForm(forms.ModelForm):
    """Formulaire d'inscription avec validation avancée"""
    
    accept_terms = forms.BooleanField(
        required=True,
        label="J'accepte les conditions générales",
        error_messages={'required': 'Vous devez accepter les conditions'}
    )
    
    class Meta:
        model = Registration
        fields = [
            'first_name', 'last_name', 'date_of_birth', 'place_of_birth', 'nationality', 'gender',
            'email', 'phone', 'address', 'city', 'postal_code',
            'emergency_contact', 'emergency_phone',
            'bac_series', 'bac_year', 'bac_school', 'bac_mention',
            'concours', 'other_info', 'photo'
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={
                'type': 'date',
                'max': '2010-12-31',
                'min': '1990-01-01'
            }),
            'other_info': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Motivations, expériences...'}),
            'address': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Adresse complète'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'Prénom'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Nom'}),
            'email': forms.EmailInput(attrs={'placeholder': 'exemple@email.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+225 XX XX XX XX XX'}),
            'concours': forms.TextInput(attrs={'placeholder': 'Ex: Ingénieur Statisticien'}),
            'place_of_birth': forms.TextInput(attrs={'placeholder': 'Ville de naissance'}),
            'nationality': forms.TextInput(attrs={'placeholder': 'Nationalité'}),
            'city': forms.TextInput(attrs={'placeholder': 'Ville de résidence'}),
            'postal_code': forms.TextInput(attrs={'placeholder': 'Code postal'}),
            'emergency_contact': forms.TextInput(attrs={'placeholder': 'Nom du contact d\'urgence'}),
            'emergency_phone': forms.TextInput(attrs={'placeholder': '+225 XX XX XX XX XX'}),
            'bac_series': forms.TextInput(attrs={'placeholder': 'Ex: C, D, E'}),
            'bac_year': forms.NumberInput(attrs={'placeholder': '2024', 'min': '2000', 'max': '2025'}),
            'bac_school': forms.TextInput(attrs={'placeholder': 'Nom de l\'établissement'}),
            'bac_mention': forms.TextInput(attrs={'placeholder': 'Ex: Bien, Très bien'}),
        }
    
    def clean_phone(self):
        """Valide le format du numéro de téléphone"""
        phone = self.cleaned_data.get('phone')
        if phone:
            # Supprimer espaces et caractères spéciaux
            phone = re.sub(r'[\s\-\(\)]', '', phone)
            # Vérifier format ivoirien
            if not re.match(r'^(\+225)?[0-9]{10}$', phone):
                raise ValidationError('Format invalide. Ex: +225 0123456789 ou 0123456789')
        return phone
    
    def clean_email(self):
        """Vérifie l'unicité de l'email"""
        email = self.cleaned_data.get('email')
        if email:
            # Vérifier si email existe déjà (sauf pour l'instance actuelle)
            qs = Registration.objects.filter(email=email)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise ValidationError('Cet email est déjà utilisé')
        return email
    
    def clean_photo(self):
        """Valide la photo uploadée"""
        photo = self.cleaned_data.get('photo')
        if photo:
            # Vérifier la taille (max 2MB)
            if photo.size > 2 * 1024 * 1024:
                raise ValidationError('La photo ne doit pas dépasser 2MB')
            # Vérifier le format
            if not photo.content_type in ['image/jpeg', 'image/png', 'image/jpg']:
                raise ValidationError('Format invalide. Utilisez JPG ou PNG')
        return photo
    
    def clean_first_name(self):
        """Valide le prénom"""
        first_name = self.cleaned_data.get('first_name')
        if first_name and len(first_name) < 2:
            raise ValidationError('Le prénom doit contenir au moins 2 caractères')
        return first_name
    
    def clean_last_name(self):
        """Valide le nom"""
        last_name = self.cleaned_data.get('last_name')
        if last_name and len(last_name) < 2:
            raise ValidationError('Le nom doit contenir au moins 2 caractères')
        return last_name


class ContactForm(forms.Form):
    """Formulaire de contact"""
    name = forms.CharField(
        max_length=120,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Votre nom complet'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'votre@email.com'})
    )
    subject = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Sujet de votre message'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 5, 'placeholder': 'Votre message...'}),
        required=True,
        min_length=10,
        error_messages={'min_length': 'Le message doit contenir au moins 10 caractères'}
    )
