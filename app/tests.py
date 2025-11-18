from django.test import TestCase, Client
from django.urls import reverse
from .models import Registration
from .forms import RegistrationForm
from django.core.files.uploadedfile import SimpleUploadedFile

class RegistrationModelTest(TestCase):
    """Tests pour le modèle Registration"""
    
    def setUp(self):
        self.registration = Registration.objects.create(
            first_name='Jean',
            last_name='Kouassi',
            email='jean.kouassi@example.com',
            phone='0123456789',
            concours='Génie Informatique'
        )
    
    def test_registration_creation(self):
        """Test création d'une inscription"""
        self.assertEqual(self.registration.first_name, 'Jean')
        self.assertEqual(self.registration.last_name, 'KOUASSI')
        self.assertEqual(self.registration.status, 'PENDING')
    
    def test_get_full_name(self):
        """Test méthode get_full_name"""
        self.assertEqual(self.registration.get_full_name(), 'Jean KOUASSI')
    
    def test_get_registration_number(self):
        """Test génération numéro d'inscription"""
        number = self.registration.get_registration_number()
        self.assertTrue(number.startswith('ENSEA-2025-'))
    
    def test_is_complete(self):
        """Test vérification dossier complet"""
        self.assertFalse(self.registration.is_complete())
        self.registration.photo = 'test.jpg'
        self.assertTrue(self.registration.is_complete())

class RegistrationFormTest(TestCase):
    """Tests pour le formulaire d'inscription"""
    
    def test_valid_form(self):
        """Test formulaire valide"""
        data = {
            'first_name': 'Marie',
            'last_name': 'Diallo',
            'email': 'marie@example.com',
            'phone': '0501234567',
            'concours': 'Génie Électrique',
            'accept_terms': True
        }
        form = RegistrationForm(data=data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_email(self):
        """Test email invalide"""
        data = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'invalid-email',
            'accept_terms': True
        }
        form = RegistrationForm(data=data)
        self.assertFalse(form.is_valid())
    
    def test_duplicate_email(self):
        """Test email en double"""
        Registration.objects.create(
            first_name='Existing',
            last_name='User',
            email='existing@example.com'
        )
        data = {
            'first_name': 'New',
            'last_name': 'User',
            'email': 'existing@example.com',
            'accept_terms': True
        }
        form = RegistrationForm(data=data)
        self.assertFalse(form.is_valid())

class ViewsTest(TestCase):
    """Tests pour les vues"""
    
    def setUp(self):
        self.client = Client()
    
    def test_home_page(self):
        """Test page d'accueil"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'app/home.html')
    
    def test_registration_page(self):
        """Test page d'inscription"""
        response = self.client.get(reverse('registration'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'app/registration.html')
    
    def test_about_page(self):
        """Test page à propos"""
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
    
    def test_programmes_page(self):
        """Test page programmes"""
        response = self.client.get(reverse('programmes'))
        self.assertEqual(response.status_code, 200)
    
    def test_faq_page(self):
        """Test page FAQ"""
        response = self.client.get(reverse('faq'))
        self.assertEqual(response.status_code, 200)

class RegistrationFlowTest(TestCase):
    """Tests du flux complet d'inscription"""
    
    def setUp(self):
        self.client = Client()
    
    def test_complete_registration_flow(self):
        """Test flux complet d'inscription"""
        # Accéder au formulaire
        response = self.client.get(reverse('registration'))
        self.assertEqual(response.status_code, 200)
        
        # Soumettre le formulaire
        data = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'phone': '0123456789',
            'concours': 'Test Concours',
            'accept_terms': True
        }
        response = self.client.post(reverse('registration'), data)
        
        # Vérifier redirection
        self.assertEqual(response.status_code, 302)
        
        # Vérifier création
        self.assertTrue(Registration.objects.filter(email='test@example.com').exists())
