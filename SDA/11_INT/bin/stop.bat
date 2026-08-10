@echo off
REM Stop INT Integration System
echo Stopping INT Integration System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq INT Integration System"
echo.
echo INT Service stopped.
pause
