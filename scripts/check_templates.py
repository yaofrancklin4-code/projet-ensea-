import glob, traceback, sys, os

# Ensure project path and settings are available when running this script
proj_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if proj_root not in sys.path:
    sys.path.insert(0, proj_root)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projet.settings')

from django.template import Template, Context
import django

# Initialise Django apps
django.setup()

base = os.path.join('app', 'templates', 'app', '*.html')
files = glob.glob(base)
print(f'Checking {len(files)} templates...')
errors = []
from django.template import exceptions as template_exceptions
for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as fh:
            content = fh.read()
        Template(content).render(Context())
        print('OK:', os.path.basename(f))
    except template_exceptions.TemplateSyntaxError as e:
        # Real syntax error in template
        print('ERR (syntax):', os.path.basename(f), '->', str(e))
        tb = traceback.format_exc()
        errors.append((f, str(e), tb))
    except Exception as e:
        # Non-syntax runtime errors (missing context, reverse errors, etc.)
        print('WARN (runtime):', os.path.basename(f), '->', e.__class__.__name__, str(e))

if errors:
    print('\nDetected template syntax errors:')
    for f, msg, tb in errors:
        print('---')
        print(f)
        print(msg)
        print(tb)
    sys.exit(2)
else:
    print('\nNo template syntax errors detected. Runtime warnings may be present.')
