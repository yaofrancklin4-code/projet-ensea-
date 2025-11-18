@echo off
chcp 65001 >nul
cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║          VISUALISATION BASE DE DONNÉES SQLite3             ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo [ÉTAPE 1] Liste des tables
echo ══════════════════════════════════════════════════════════════
.\env\Scripts\python.exe -c "import sqlite3; conn = sqlite3.connect('db.sqlite3'); cursor = conn.cursor(); cursor.execute('SELECT name FROM sqlite_master WHERE type=\"table\" ORDER BY name'); [print(f'  {i+1}. {t[0]}') for i, t in enumerate(cursor.fetchall())]; conn.close()"
echo.
echo.
echo [ÉTAPE 2] Données de la table app_registration
echo ══════════════════════════════════════════════════════════════
.\env\Scripts\python.exe -c "import sqlite3; conn = sqlite3.connect('db.sqlite3'); cursor = conn.cursor(); cursor.execute('SELECT id, first_name, last_name, email, phone, concours, status, created_at FROM app_registration ORDER BY id'); rows = cursor.fetchall(); print(''); [print(f'  ┌─ INSCRIPTION #{r[0]} ─────────────────────────────────────\n  │ Nom: {r[2]} {r[1]}\n  │ Email: {r[3]}\n  │ Téléphone: {r[4]}\n  │ Concours: {r[5]}\n  │ Statut: {r[6]}\n  │ Date: {r[7][:19]}\n  └────────────────────────────────────────────────────────\n') for r in rows]; conn.close()"
echo.
pause
