@echo off
echo === Verification du serveur Django ===
echo.
netstat -aon | find ":8000" && (
    echo [ACTIF] Le serveur tourne sur le port 8000
    echo.
    echo Pour arreter, executez: stop_server.bat
) || (
    echo [INACTIF] Aucun serveur actif sur le port 8000
    echo.
    echo Pour demarrer, executez: start_server.bat
)
echo.
pause
