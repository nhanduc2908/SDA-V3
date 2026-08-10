@echo off
REM Stop PLUGINS System
echo Stopping PLUGINS System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq PLUGINS System"
echo.
echo Plugins Service stopped.
pause
