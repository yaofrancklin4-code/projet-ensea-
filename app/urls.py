from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('vie-etudiante/', views.vie_etudiante, name='vie_etudiante'),
    path('programmes/', views.programmes, name='programmes'),
    path('faq/', views.faq, name='faq'),
    path('resultats/', views.resultats, name='resultats'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('infrastructures/', views.infrastructures, name='infrastructures'),
    path('athletes/', views.athletes, name='athletes'),
    path('contact/', views.contact_view, name='contact'),
    path('inscription/', views.registration_view, name='registration'),
    path('inscription/success/<int:pk>/', views.registration_success, name='registration_success'),
    path('inscription/pdf/<int:pk>/', views.registration_pdf, name='registration_pdf'),
    path('recherche/', views.search_registration, name='search_registration'),
    path('statistiques/', views.statistics_view, name='statistics'),
    path('connexion/', views.login_view, name='login'),
    path('mon-espace/', views.student_dashboard_view, name='student_dashboard'),
    path('deconnexion/', views.logout_view, name='logout'),
    path('actualites/', views.actualites_view, name='actualites'),
    path('recherche/', views.recherche_view, name='recherche'),
    path('partenaires/', views.partenaires_view, name='partenaires'),
    path('inscriptions/liste/', views.liste_inscriptions_view, name='liste_inscriptions'),
]
