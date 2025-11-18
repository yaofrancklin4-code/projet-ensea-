import sqlite3
import os
import sys
from pprint import pprint

def main():
    table = sys.argv[1] if len(sys.argv) > 1 else 'app_athlete'
    DB = os.path.join(os.getcwd(), 'db.sqlite3')
    if not os.path.exists(DB):
        print('Database not found:', DB)
        return
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    try:
        cur.execute(f"PRAGMA table_info('{table}')")
        cols = [r[1] for r in cur.fetchall()]
        print('Columns:', cols)
        cur.execute(f"SELECT * FROM {table} LIMIT 20")
        rows = cur.fetchall()
        print(f'First {len(rows)} rows:')
        for r in rows:
            pprint(r)
    except Exception as e:
        print('Error querying table:', e)
    finally:
        conn.close()

if __name__ == '__main__':
    main()
