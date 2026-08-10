@echo off
REM Stop NTS System
echo Stopping NTS System...
taskkill /F /IM java.exe /FI "WINDOWTITLE eq NTS System"
echo.
echo NTS Service stopped.
pause
