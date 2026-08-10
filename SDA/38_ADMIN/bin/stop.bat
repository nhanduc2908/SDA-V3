@echo off
REM Stop ADMIN System
echo Stopping ADMIN System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq ADMIN System"
echo.
echo ADMIN Service stopped.
pause
