@echo off
REM Stop ROC System
echo Stopping ROC System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq ROC System"
echo.
echo ROC Service stopped.
pause
