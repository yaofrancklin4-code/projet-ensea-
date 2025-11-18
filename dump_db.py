import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

with open('db_dump.txt', 'w', encoding='utf-8') as f:
    f.write('='*80 + '\n')
    f.write('BASE DE DONNEES SQLite3 - ENSEA\n')
    f.write('='*80 + '\n\n')
    
    cursor.execute('SELECT name FROM sqlite_master WHERE type="table" ORDER BY name')
    tables = cursor.fetchall()
    f.write(f'NOMBRE DE TABLES: {len(tables)}\n\n')
    
    for table in tables:
        table_name = table[0]
        f.write(f'\n{"="*80}\n')
        f.write(f'TABLE: {table_name}\n')
        f.write(f'{"="*80}\n\n')
        
        cursor.execute(f'PRAGMA table_info({table_name})')
        cols = cursor.fetchall()
        f.write('COLONNES:\n')
        for col in cols:
            f.write(f'  - {col[1]} ({col[2]})\n')
        
        cursor.execute(f'SELECT COUNT(*) FROM {table_name}')
        count = cursor.fetchone()[0]
        f.write(f'\nNOMBRE DE LIGNES: {count}\n')
        
        if table_name == 'app_registration' and count > 0:
            cursor.execute(f'SELECT * FROM {table_name}')
            rows = cursor.fetchall()
            col_names = [col[1] for col in cols]
            f.write(f'\nDONNEES:\n')
            f.write('-'*80 + '\n')
            for row in rows:
                for i, val in enumerate(row):
                    f.write(f'{col_names[i]}: {val}\n')
                f.write('-'*80 + '\n')

conn.close()
print('[OK] Fichier cree: db_dump.txt')
