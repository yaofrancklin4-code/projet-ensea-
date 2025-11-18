@echo off
echo Arret du serveur Django...
for /f "tokens=5" %%a in ('netstat -aon ^| find ":8000" ^| find "LISTENING"') do taskkill /F /PID %%a
echo Serveur arrete!
pause
