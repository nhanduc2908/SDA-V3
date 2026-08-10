@echo off
REM Stop MON System
echo Stopping MON System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq MON System"
echo.
echo Monitoring Service stopped.
pause
