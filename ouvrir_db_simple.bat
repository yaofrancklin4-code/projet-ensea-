@echo off
echo ========================================
echo   OUVERTURE BASE DE DONNEES SQLite3
echo ========================================
echo.
echo Le fichier db.sqlite3 se trouve ici:
echo %cd%\db.sqlite3
echo.
echo OPTION 1: Telechargez DB Browser for SQLite
echo https://sqlitebrowser.org/dl/
echo.
echo OPTION 2: Utilisez le shell interactif
echo.
pause
.\env\Scripts\python.exe manage.py pydbshell
