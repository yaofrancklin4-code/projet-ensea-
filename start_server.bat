@echo off
echo Arret des anciens serveurs...
for /f "tokens=5" %%a in ('netstat -aon ^| find ":8000" ^| find "LISTENING"') do taskkill /F /PID %%a 2>nul
timeout /t 2 /nobreak >nul
echo Demarrage du serveur Django...
cd /d "c:\Users\Franki\Desktop\django(defaut) - Copie 2\projet"
.\env\Scripts\python.exe manage.py runserver
pause
