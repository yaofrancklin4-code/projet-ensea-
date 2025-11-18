import sqlite3
import os
from pprint import pprint

DB = os.path.join(os.getcwd(), 'db.sqlite3')
print('Using database:', DB)
if not os.path.exists(DB):
    print('Database file not found:', DB)
    raise SystemExit(1)

conn = sqlite3.connect(DB)
cur = conn.cursor()

print('\nTables:')
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
tables = [r[0] for r in cur.fetchall()]
pprint(tables)

TABLE = 'app_registration'
print(f"\nSQL for table '{TABLE}':")
cur.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?;", (TABLE,))
row = cur.fetchone()
if row:
    print(row[0])
else:
    print('No such table:', TABLE)

print(f"\nPRAGMA table_info('{TABLE}'):")
try:
    cur.execute(f"PRAGMA table_info('{TABLE}')")
    pprint(cur.fetchall())
except Exception as e:
    print('Error reading PRAGMA:', e)

print(f"\nFirst 5 rows from '{TABLE}':")
try:
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 5")
    rows = cur.fetchall()
    pprint(rows)
except Exception as e:
    print('Error selecting rows:', e)

conn.close()
