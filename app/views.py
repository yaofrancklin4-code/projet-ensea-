from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.conf import settings
from django.contrib import messages
from django.core.paginator import Paginator
from django.core.cache import cache
from django.db.models import Q, Count
from django.views.decorators.cache import cache_page
import os
import io
import logging

from .models import Athlete, Registration
from .forms import RegistrationForm

logger = logging.getLogger(__name__)

# PDF generation
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from django.contrib.staticfiles import finders
from django.core.mail import EmailMessage
from .forms import ContactForm
from django.core.mail import send_mail

def home(request):
    return render(request, 'app/home.html')

def about(request):
    return render(request, 'app/about.html')

def vie_etudiante(request):
    return render(request, 'app/vie_etudiante.html')

def infrastructures(request):
    return render(request, 'app/infrastructures.html')

def athletes(request):
    athletes = Athlete.objects.all()
    return render(request, 'app/athletes.html', {'athletes': athletes})

def contact(request):
    return render(request, 'app/contact.html')

def programmes(request):
    return render(request, 'app/programmes.html')

def faq(request):
    return render(request, 'app/faq.html')

def resultats(request):
    return render(request, 'app/resultats.html')

def dashboard(request):
    return render(request, 'app/dashboard.html')


def registration_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                reg = form.save()
                logger.info(f"Nouvelle inscription: {reg.email}")

                pdf_bytes = generate_registration_pdf_bytes(reg)

                try:
                    subject = "Fiche d'inscription ENSEA"
                    body = "Bonjour,\n\nVeuillez trouver en pièce jointe votre fiche d'inscription au concours.\n\nCordialement,\nENSEA"
                    from_email = settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'no-reply@example.com'
                    email = EmailMessage(subject, body, from_email, [reg.email])
                    filename = f"inscription_{reg.pk}.pdf"
                    email.attach(filename, pdf_bytes, 'application/pdf')
                    email.send(fail_silently=True)
                    logger.info(f"Email envoyé à {reg.email}")
                except Exception as e:
                    logger.error(f"Erreur envoi email: {e}")

                messages.success(request, 'Inscription réussie ! Consultez votre email.')
                cache.delete('stats_cache')
                return redirect('registration_success', pk=reg.pk)
            except Exception as e:
                logger.error(f"Erreur inscription: {e}")
                form.add_error(None, f"Erreur lors de l'inscription: {str(e)}")
                messages.error(request, 'Erreur lors de l\'inscription.')
    else:
        form = RegistrationForm()
    return render(request, 'app/registration.html', {'form': form})


def registration_success(request, pk):
    reg = get_object_or_404(Registration, pk=pk)
    return render(request, 'app/registration_success.html', {'reg': reg})


def registration_pdf(request, pk):
    reg = get_object_or_404(Registration, pk=pk)
    pdf_bytes = generate_registration_pdf_bytes(reg)
    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    filename = f"inscription_{reg.pk}.pdf"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response

def contact_view(request):
    success = False
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            from_email = form.cleaned_data['email']
            try:
                send_mail(subject, message, from_email, [settings.DEFAULT_FROM_EMAIL], fail_silently=False)
                success = True
            except Exception:
                success = False
    else:
        form = ContactForm()
    return render(request, 'app/contact.html', {'form': form, 'success': success})

def search_registration(request):
    searched = False
    registration = None
    if request.GET.get('email'):
        searched = True
        email = request.GET.get('email')
        try:
            registration = Registration.objects.get(email=email)
        except Registration.DoesNotExist:
            registration = None
    return render(request, 'app/search_results.html', {'searched': searched, 'registration': registration})

@cache_page(60 * 5)
def statistics_view(request):
    stats = cache.get('stats_cache')
    
    if not stats:
        total = Registration.objects.count()
        validated = Registration.objects.filter(status='VALIDATED').count()
        pending = Registration.objects.filter(status='PENDING').count()
        complete = Registration.objects.filter(
            Q(first_name__isnull=False) & Q(last_name__isnull=False) & 
            Q(email__isnull=False) & Q(phone__isnull=False) & Q(photo__isnull=False)
        ).count()
        complete_pct = int((complete / total * 100)) if total > 0 else 0
        
        by_concours = Registration.objects.values('concours').annotate(count=Count('id')).order_by('-count')
        concours_dict = {item['concours']: item['count'] for item in by_concours}
        
        recent = Registration.objects.order_by('-created_at')[:5]
        
        stats = {
            'total_registrations': total,
            'validated_count': validated,
            'pending_count': pending,
            'complete_percentage': complete_pct,
            'by_concours': concours_dict,
            'recent_registrations': list(recent)
        }
        cache.set('stats_cache', stats, 300)
    
    return render(request, 'app/statistics.html', stats)

def login_view(request):
    error = None
    if request.method == 'POST':
        email = request.POST.get('email')
        date_of_birth = request.POST.get('date_of_birth')
        try:
            registration = Registration.objects.get(email=email, date_of_birth=date_of_birth)
            request.session['student_id'] = registration.pk
            return redirect('student_dashboard')
        except Registration.DoesNotExist:
            error = "Email ou date de naissance incorrects. Veuillez réessayer."
    return render(request, 'app/login.html', {'error': error})

def student_dashboard_view(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('login')
    registration = get_object_or_404(Registration, pk=student_id)
    return render(request, 'app/student_dashboard.html', {'registration': registration})

def logout_view(request):
    if 'student_id' in request.session:
        del request.session['student_id']
    return redirect('home')

def actualites_view(request):
    return render(request, 'app/actualites.html')

def recherche_view(request):
    return render(request, 'app/recherche.html')

def partenaires_view(request):
    return render(request, 'app/partenaires.html')

def liste_inscriptions_view(request):
    search = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    
    inscriptions = Registration.objects.all()
    
    if search:
        inscriptions = inscriptions.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search)
        )
    
    if status_filter:
        inscriptions = inscriptions.filter(status=status_filter)
    
    inscriptions = inscriptions.order_by('-created_at')
    
    paginator = Paginator(inscriptions, 20)
    page = request.GET.get('page', 1)
    inscriptions_page = paginator.get_page(page)
    
    return render(request, 'app/liste_inscriptions.html', {
        'inscriptions': inscriptions_page,
        'search': search,
        'status_filter': status_filter
    })

def generate_registration_pdf_bytes(registration):
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    from datetime import datetime
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = []
    styles = getSampleStyleSheet()
    width, height = A4
    
    # Styles personnalisés
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=20, textColor=colors.HexColor('#0ea5e9'), alignment=TA_CENTER, spaceAfter=12, fontName='Helvetica-Bold')
    heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=14, textColor=colors.HexColor('#0c4a6e'), spaceAfter=10, spaceBefore=12, fontName='Helvetica-Bold')
    normal_style = ParagraphStyle('CustomNormal', parent=styles['Normal'], fontSize=10, leading=14, alignment=TA_JUSTIFY)
    
    # En-tête
    story.append(Paragraph("ÉCOLE NATIONALE SUPÉRIEURE DE STATISTIQUE ET D'ÉCONOMIE APPLIQUÉE", title_style))
    story.append(Paragraph("ENSEA - CÔTE D'IVOIRE", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=12, textColor=colors.HexColor('#64748b'), alignment=TA_CENTER, spaceAfter=20)))
    story.append(Spacer(1, 10*mm))
    
    # Titre principal
    story.append(Paragraph("FICHE D'INSCRIPTION AU CONCOURS D'ENTRÉE 2025", ParagraphStyle('MainTitle', parent=styles['Heading1'], fontSize=16, textColor=colors.HexColor('#0ea5e9'), alignment=TA_CENTER, spaceAfter=15, fontName='Helvetica-Bold')))
    story.append(Paragraph(f"Numéro de dossier: ENSEA-2025-{registration.pk:06d}", ParagraphStyle('DocNum', parent=styles['Normal'], fontSize=10, textColor=colors.HexColor('#64748b'), alignment=TA_CENTER, spaceAfter=20)))
    story.append(Spacer(1, 5*mm))
    
    # Section 1: Informations personnelles
    story.append(Paragraph("1. INFORMATIONS PERSONNELLES", heading_style))
    data_perso = [
        ['Nom de famille:', registration.last_name.upper()],
        ['Prénom(s):', registration.first_name],
        ['Date de naissance:', str(registration.date_of_birth) if registration.date_of_birth else 'Non renseignée'],
        ['Lieu de naissance:', 'À compléter'],
        ['Nationalité:', 'Ivoirienne'],
        ['Sexe:', 'À compléter'],
    ]
    table_perso = Table(data_perso, colWidths=[60*mm, 100*mm])
    table_perso.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e0f2fe')),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#0c4a6e')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#bae6fd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(table_perso)
    story.append(Spacer(1, 5*mm))
    
    # Section 2: Coordonnées
    story.append(Paragraph("2. COORDONNÉES", heading_style))
    data_contact = [
        ['Adresse complète:', registration.address or 'Non renseignée'],
        ['Ville:', 'Abidjan'],
        ['Téléphone mobile:', registration.phone or 'Non renseigné'],
        ['Email:', registration.email],
        ['Personne à contacter en cas d\'urgence:', 'À compléter'],
        ['Téléphone urgence:', 'À compléter'],
    ]
    table_contact = Table(data_contact, colWidths=[60*mm, 100*mm])
    table_contact.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e0f2fe')),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#0c4a6e')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#bae6fd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(table_contact)
    story.append(Spacer(1, 5*mm))
    
    # Section 3: Parcours académique
    story.append(Paragraph("3. PARCOURS ACADÉMIQUE", heading_style))
    data_academic = [
        ['Série du Baccalauréat:', 'À compléter (C, D, E)'],
        ['Année d\'obtention:', 'À compléter'],
        ['Établissement:', 'À compléter'],
        ['Mention obtenue:', 'À compléter'],
        ['Moyenne générale:', 'À compléter'],
    ]
    table_academic = Table(data_academic, colWidths=[60*mm, 100*mm])
    table_academic.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e0f2fe')),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#0c4a6e')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#bae6fd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(table_academic)
    story.append(Spacer(1, 5*mm))
    
    # Section 4: Choix de filière
    story.append(Paragraph("4. CHOIX DE FILIÈRE", heading_style))
    data_filiere = [
        ['Concours/Filière choisie:', registration.concours],
        ['Choix secondaire:', 'À compléter'],
        ['Motivation:', registration.other_info or 'Non renseignée'],
    ]
    table_filiere = Table(data_filiere, colWidths=[60*mm, 100*mm])
    table_filiere.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e0f2fe')),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#0c4a6e')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#bae6fd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(table_filiere)
    story.append(Spacer(1, 8*mm))
    
    # Section 5: Documents à fournir
    story.append(Paragraph("5. DOCUMENTS À FOURNIR", heading_style))
    story.append(Paragraph("Les documents suivants doivent être fournis pour compléter votre dossier:", normal_style))
    story.append(Spacer(1, 3*mm))
    docs_list = [
        '☐ Copie certifiée conforme du diplôme du Baccalauréat',
        '☐ Relevé de notes du Baccalauréat',
        '☐ Certificat de nationalité ou copie de la carte d\'identité',
        '☐ Extrait d\'acte de naissance',
        '☐ 4 photos d\'identité récentes',
        '☐ Certificat médical de moins de 3 mois',
        '☐ Reçu de paiement des frais de dossier (15 000 FCFA)',
    ]
    for doc in docs_list:
        story.append(Paragraph(doc, ParagraphStyle('DocList', parent=styles['Normal'], fontSize=10, leftIndent=10, spaceAfter=4)))
    story.append(Spacer(1, 8*mm))
    
    # Section 6: Informations importantes
    story.append(Paragraph("6. INFORMATIONS IMPORTANTES", heading_style))
    info_text = """<b>Calendrier du concours:</b><br/>
    - Date limite de dépôt des dossiers: 30 Juin 2025<br/>
    - Épreuves écrites: 15-17 Juillet 2025<br/>
    - Publication des résultats écrits: 25 Juillet 2025<br/>
    - Épreuves orales (admissibles): 5-10 Août 2025<br/>
    - Résultats définitifs: 20 Août 2025<br/><br/>
    <b>Matières du concours:</b> Mathématiques, Statistiques, Économie, Culture générale<br/><br/>
    <b>Frais de scolarité (en cas d'admission):</b> 500 000 FCFA/an (possibilité de bourses)"""
    story.append(Paragraph(info_text, normal_style))
    story.append(Spacer(1, 8*mm))
    
    # Section 7: Engagement
    story.append(Paragraph("7. ENGAGEMENT DU CANDIDAT", heading_style))
    engagement_text = """Je soussigné(e) <b>{} {}</b>, certifie sur l'honneur l'exactitude des informations fournies dans ce dossier. 
    Je m'engage à fournir tous les documents requis dans les délais impartis et à respecter le règlement intérieur de l'ENSEA en cas d'admission. 
    Je reconnais avoir pris connaissance des conditions d'admission et des modalités du concours.""".format(registration.first_name, registration.last_name.upper())
    story.append(Paragraph(engagement_text, normal_style))
    story.append(Spacer(1, 10*mm))
    
    # Signature
    data_signature = [
        ['Date d\'inscription:', datetime.now().strftime('%d/%m/%Y'), 'Signature du candidat:'],
        ['', '', ''],
    ]
    table_signature = Table(data_signature, colWidths=[50*mm, 50*mm, 70*mm])
    table_signature.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('LINEABOVE', (2, 1), (2, 1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(table_signature)
    story.append(Spacer(1, 10*mm))
    
    # Pied de page
    footer_text = """<i>ENSEA - BP 1234 Abidjan, Côte d'Ivoire | Tél: +225 05 01 70 78 87 | Email: admissions@ensea.ci | www.ensea.ci</i>"""
    story.append(Paragraph(footer_text, ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.HexColor('#64748b'), alignment=TA_CENTER)))
    
    try:
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    except Exception as e:
        print(f"Erreur PDF avancé: {e}")
        # Générer un PDF clair et lisible
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        from datetime import datetime
        
        # === FOND BLANC PROPRE ===
        c.setFillColorRGB(1, 1, 1)  # Blanc
        c.rect(0, 0, width, height, fill=1, stroke=0)
        
        # === EN-TÊTE SIMPLE ===
        # Bande bleue
        c.setFillColorRGB(0.055, 0.290, 0.431)
        c.rect(0, height - 100, width, 100, fill=1, stroke=0)
        
        # Bande orange
        c.setFillColorRGB(0.992, 0.729, 0.455)
        c.rect(0, height - 105, width, 5, fill=1, stroke=0)
        
        # === TITRE PRINCIPAL ===
        c.setFillColorRGB(1, 1, 1)
        c.setFont('Helvetica-Bold', 24)
        c.drawCentredString(width/2, height - 35, "ÉCOLE NATIONALE SUPÉRIEURE")
        c.setFont('Helvetica-Bold', 18)
        c.drawCentredString(width/2, height - 58, "DE STATISTIQUE ET D'ÉCONOMIE APPLIQUÉE")
        c.setFont('Helvetica', 11)
        c.drawCentredString(width/2, height - 80, "ENSEA - CÔTE D'IVOIRE")
        
        # === SOUS-TITRE ===
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 16)
        c.drawCentredString(width/2, height - 125, "FICHE D'INSCRIPTION AU CONCOURS 2025")
        c.setLineWidth(2)
        c.setStrokeColorRGB(0.055, 0.290, 0.431)
        c.line(width/2 - 180, height - 132, width/2 + 180, height - 132)
        
        # === NUMÉRO DE DOSSIER ===
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 11)
        c.drawCentredString(width/2, height - 150, f"N° DOSSIER: ENSEA-2025-{registration.pk:06d}")
        
        # === PHOTO DU CANDIDAT ===
        photo_x = width - 120
        photo_y = height - 250
        if registration.photo:
            try:
                photo_path = registration.photo.path
                # Photo
                c.drawImage(photo_path, photo_x, photo_y, width=85, height=105, preserveAspectRatio=True, mask='auto')
                # Bordure noire
                c.setStrokeColorRGB(0, 0, 0)
                c.setLineWidth(2)
                c.rect(photo_x, photo_y, 85, 105)
                # Label
                c.setFillColorRGB(0, 0, 0)
                c.setFont('Helvetica', 8)
                c.drawCentredString(photo_x + 42.5, photo_y - 12, "PHOTO")
            except:
                pass
        
        # === SECTION 1: INFORMATIONS PERSONNELLES ===
        y = height - 185
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(50, y, "INFORMATIONS PERSONNELLES")
        c.setStrokeColorRGB(0, 0, 0)
        c.setLineWidth(1)
        c.line(50, y - 3, 300, y - 3)
        
        y -= 20
        fields = [
            ("Nom:", registration.last_name.upper()),
            ("Prénom:", registration.first_name),
            ("Date de naissance:", str(registration.date_of_birth) if registration.date_of_birth else 'Non renseignée'),
        ]
        
        for label, value in fields:
            c.setFillColorRGB(0, 0, 0)
            c.setFont('Helvetica-Bold', 10)
            c.drawString(55, y, label)
            c.setFont('Helvetica', 10)
            c.drawString(150, y, value)
            y -= 18
        
        # === SECTION 2: COORDONNÉES ===
        y -= 15
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(50, y, "COORDONNÉES")
        c.setLineWidth(1)
        c.line(50, y - 3, 300, y - 3)
        
        y -= 20
        contact_fields = [
            ("Email:", registration.email),
            ("Téléphone:", registration.phone or 'Non renseigné'),
            ("Adresse:", (registration.address or 'Non renseignée')[:60]),
        ]
        
        for label, value in contact_fields:
            c.setFillColorRGB(0, 0, 0)
            c.setFont('Helvetica-Bold', 10)
            c.drawString(55, y, label)
            c.setFont('Helvetica', 10)
            c.drawString(150, y, value)
            y -= 18
        
        # === SECTION 3: INSCRIPTION ===
        y -= 15
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(50, y, "INSCRIPTION")
        c.setLineWidth(1)
        c.line(50, y - 3, 300, y - 3)
        
        y -= 20
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 10)
        c.drawString(55, y, "Concours/Filière:")
        c.setFont('Helvetica', 10)
        c.drawString(150, y, registration.concours)
        
        if registration.other_info:
            y -= 20
            c.setFont('Helvetica-Bold', 10)
            c.drawString(55, y, "Motivations:")
            c.setFont('Helvetica', 9)
            lines = registration.other_info.split('\n')
            for line in lines[:3]:
                y -= 12
                c.drawString(55, y, line[:80] if len(line) > 80 else line)
        
        # === ENCADRÉ IMPORTANT ===
        y -= 40
        c.setStrokeColorRGB(0, 0, 0)
        c.setLineWidth(2)
        c.rect(40, y - 55, width - 80, 50)
        
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 11)
        c.drawString(50, y - 15, "INFORMATIONS IMPORTANTES")
        
        c.setFont('Helvetica', 9)
        c.drawString(50, y - 30, "Date limite: 30 Juin 2025")
        c.drawString(50, y - 42, "Épreuves: 15-17 Juillet 2025")
        c.drawString(280, y - 30, "Frais: 15 000 FCFA")
        c.drawString(280, y - 42, "Résultats: 20 Août 2025")
        
        # === PIED DE PAGE ===
        c.setStrokeColorRGB(0, 0, 0)
        c.setLineWidth(1)
        c.line(50, 80, width - 50, 80)
        
        c.setFillColorRGB(0, 0, 0)
        c.setFont('Helvetica-Bold', 9)
        c.drawCentredString(width/2, 60, "ENSEA - BP 1234 Abidjan, Côte d'Ivoire")
        c.setFont('Helvetica', 8)
        c.drawCentredString(width/2, 48, "Tél: +225 05 01 70 78 87 | Email: admissions@ensea.ci | www.ensea.ci")
        
        c.setFont('Helvetica', 8)
        c.drawString(50, 25, f"Abidjan, le {datetime.now().strftime('%d/%m/%Y')}")
        c.drawRightString(width - 50, 25, "Signature du candidat")
        c.setLineWidth(1)
        c.line(width - 150, 23, width - 50, 23)
        
        c.showPage()
        c.save()
        buffer.seek(0)
        return buffer.getvalue()

