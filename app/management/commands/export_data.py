import csv
from django.core.management.base import BaseCommand
from app.models import Registration

class Command(BaseCommand):
    help = 'Exporter les inscriptions en CSV'

    def add_arguments(self, parser):
        parser.add_argument('--output', type=str, default='inscriptions_export.csv')

    def handle(self, *args, **options):
        output_file = options['output']
        
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                'ID', 'Prénom', 'Nom', 'Email', 'Téléphone', 
                'Concours', 'Statut', 'Date inscription'
            ])
            
            for reg in Registration.objects.all():
                writer.writerow([
                    reg.pk,
                    reg.first_name,
                    reg.last_name,
                    reg.email,
                    reg.phone,
                    reg.concours,
                    reg.get_status_display(),
                    reg.created_at.strftime('%d/%m/%Y %H:%M')
                ])
        
        self.stdout.write(self.style.SUCCESS(f'Export réussi: {output_file}'))
