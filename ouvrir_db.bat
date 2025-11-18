@echo off
echo ========================================
echo   OUVERTURE BASE DE DONNEES SQLite3
echo ========================================
echo.
echo Tentative 1: DB Browser for SQLite
start "" "C:\Program Files\DB Browser for SQLite\DB Browser for SQLite.exe" "db.sqlite3" 2>nul
if %errorlevel% equ 0 goto :success

echo Tentative 2: SQLiteStudio
start "" "C:\Program Files\SQLiteStudio\SQLiteStudio.exe" "db.sqlite3" 2>nul
if %errorlevel% equ 0 goto :success

echo Tentative 3: Telechargement DB Browser
echo.
echo Aucun logiciel SQLite trouve.
echo.
echo Telechargez DB Browser for SQLite:
echo https://sqlitebrowser.org/dl/
echo.
echo Ou utilisez la commande pydbshell:
echo .\env\Scripts\python.exe manage.py pydbshell
echo.
pause
exit

:success
echo Base de donnees ouverte avec succes!
timeout /t 2 >nul
