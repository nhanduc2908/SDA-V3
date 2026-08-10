@echo off
REM Stop BRS System
echo Stopping BRS System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq BRS System"
echo.
echo BRS Service stopped.
pause
