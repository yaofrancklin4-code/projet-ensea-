@echo off
echo ========================================
echo     SHELL SQLite3 - ENSEA
echo ========================================
echo.
echo Commandes disponibles:
echo   .tables          - Lister les tables
echo   .schema TABLE    - Structure d'une table
echo   SELECT * FROM app_registration;
echo   .exit            - Quitter
echo.
echo ========================================
echo.
.\env\Scripts\python.exe manage.py pydbshell
