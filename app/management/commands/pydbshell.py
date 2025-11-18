import sys
from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Lightweight dbshell implemented in Python (no sqlite3 binary required)'

    def handle(self, *args, **options):
        """
        Usage:
          python manage.py pydbshell
        Then use commands similar to sqlite3:
          .tables                - list tables
          .schema <table>       - show CREATE TABLE for <table>
          Any other line is treated as SQL and executed; results are printed.

        The command also accepts piped input, so you can do:
          $cmd = '.tables`n.schema app_athlete'; $cmd | python manage.py pydbshell
        """

        def list_tables(cur):
            cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
            rows = cur.fetchall()
            for r in rows:
                self.stdout.write(str(r[0]))

        def show_schema(cur, table):
            # Use direct string formatting here to avoid driver-specific param formatting issues
            cur.execute(f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table}';")
            row = cur.fetchone()
            if row and row[0]:
                self.stdout.write(row[0])
            else:
                self.stderr.write(f'No such table: {table}')

        cur = connection.cursor()

        if not sys.stdin.isatty():
            # Read piped commands
            data = sys.stdin.read().splitlines()
        else:
            # Interactive: read lines until EOF or .exit
            self.stdout.write('pydbshell — tapez .tables, .schema <table>, SQL ou .exit')
            data = []
            try:
                while True:
                    line = input('sqlite> ')
                    data.append(line)
                    if line.strip() in ('.exit', '.quit'):
                        break
            except (EOFError, KeyboardInterrupt):
                pass

        for line in data:
            line = line.strip()
            if not line:
                continue
            if line.startswith('.'):
                parts = line.split()
                cmd = parts[0]
                if cmd == '.tables':
                    list_tables(cur)
                elif cmd == '.schema' and len(parts) >= 2:
                    show_schema(cur, parts[1])
                elif cmd in ('.exit', '.quit'):
                    return
                else:
                    self.stderr.write(f'Unknown dot-command: {line}')
                continue

            # treat as SQL
            try:
                cur.execute(line)
                if cur.description:
                    cols = [d[0] for d in cur.description]
                    rows = cur.fetchall()
                    # print header
                    self.stdout.write(' | '.join(cols))
                    for r in rows:
                        self.stdout.write(' | '.join([str(x) for x in r]))
                else:
                    # non-select statement
                    connection.commit()
                    self.stdout.write('OK')
            except Exception as e:
                self.stderr.write(f'Error executing SQL: {e}')
