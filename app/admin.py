from django.contrib import admin
from .models import Registration, Athlete
from django.utils.html import format_html
from django.http import HttpResponse
import csv

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    """Interface admin enrichie pour les inscriptions"""
    
    list_display = ['registration_number', 'full_name', 'email', 'phone', 'concours', 'status_badge', 'created_at']
    list_filter = ['status', 'concours', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    readonly_fields = ['created_at', 'updated_at']
    list_per_page = 25
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'date_of_birth', 'photo')
        }),
        ('Coordonnées', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Inscription', {
            'fields': ('concours', 'other_info', 'status')
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['validate_registrations', 'reject_registrations', 'export_to_csv']
    
    def registration_number(self, obj):
        return obj.get_registration_number()
    registration_number.short_description = 'N° Inscription'
    
    def full_name(self, obj):
        return obj.get_full_name()
    full_name.short_description = 'Nom complet'
    full_name.admin_order_field = 'last_name'
    
    def status_badge(self, obj):
        colors = {
            'PENDING': '#fed7aa',
            'VALIDATED': '#86efac',
            'REJECTED': '#fca5a5'
        }
        return format_html(
            '<span style="background:{}; padding:5px 10px; border-radius:5px; color:#000; font-weight:600;">{}</span>',
            colors.get(obj.status, '#e5e7eb'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Statut'
    
    def validate_registrations(self, request, queryset):
        updated = queryset.update(status='VALIDATED')
        self.message_user(request, f'{updated} inscription(s) validée(s)')
    validate_registrations.short_description = 'Valider les inscriptions sélectionnées'
    
    def reject_registrations(self, request, queryset):
        updated = queryset.update(status='REJECTED')
        self.message_user(request, f'{updated} inscription(s) rejetée(s)')
    reject_registrations.short_description = 'Rejeter les inscriptions sélectionnées'
    
    def export_to_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="inscriptions.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['N°', 'Prénom', 'Nom', 'Email', 'Téléphone', 'Concours', 'Statut', 'Date'])
        
        for obj in queryset:
            writer.writerow([
                obj.get_registration_number(),
                obj.first_name,
                obj.last_name,
                obj.email,
                obj.phone,
                obj.concours,
                obj.get_status_display(),
                obj.created_at.strftime('%d/%m/%Y')
            ])
        
        return response
    export_to_csv.short_description = 'Exporter en CSV'

@admin.register(Athlete)
class AthleteAdmin(admin.ModelAdmin):
    list_display = ['name', 'sport', 'date_of_birth']
    list_filter = ['sport']
    search_fields = ['name', 'sport']
