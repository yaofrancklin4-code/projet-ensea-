@echo off
chcp 65001 >nul
echo ╔════════════════════════════════════════╗
echo ║   BASE DE DONNÉES SQLite3 - ENSEA     ║
echo ╚════════════════════════════════════════╝
echo.
echo [1] LISTE DES TABLES
echo ────────────────────────────────────────
.\env\Scripts\python.exe -c "import sqlite3; conn = sqlite3.connect('db.sqlite3'); cursor = conn.cursor(); cursor.execute('SELECT name FROM sqlite_master WHERE type=\"table\" ORDER BY name'); tables = cursor.fetchall(); [print(f'  • {table[0]}') for table in tables]; conn.close()"
echo.
echo [2] DONNÉES TABLE app_registration
echo ────────────────────────────────────────
.\env\Scripts\python.exe -c "import sqlite3; conn = sqlite3.connect('db.sqlite3'); cursor = conn.cursor(); cursor.execute('SELECT * FROM app_registration'); rows = cursor.fetchall(); cursor.execute('PRAGMA table_info(app_registration)'); cols = [col[1] for col in cursor.fetchall()]; print('  ' + ' | '.join(cols)); print('  ' + '-'*150); [print('  ' + ' | '.join([str(x) if x else 'NULL' for x in row])) for row in rows]; conn.close()"
echo.
echo [3] SHELL INTERACTIF
echo ────────────────────────────────────────
echo Voulez-vous ouvrir le shell SQLite? (O/N)
set /p choice="> "
if /i "%choice%"=="O" (
    echo.
    echo Commandes: .tables, .schema TABLE, SELECT * FROM app_registration;
    echo.
    .\env\Scripts\python.exe manage.py pydbshell
)
echo.
pause
