@echo off
REM Stop NOC System
echo Stopping NOC System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq NOC System"
echo.
echo NOC Service stopped.
pause
