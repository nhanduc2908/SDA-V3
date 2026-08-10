@echo off
REM Stop CACHE System
echo Stopping CACHE System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq CACHE System"
echo.
echo Cache Service stopped.
pause
