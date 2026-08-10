@echo off
REM Start BRS System
echo ========================================
echo  BRS Backup & Recovery System
echo  Module: 37_BRS
echo ========================================
echo.
echo Starting BRS Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx2048m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\brs-system-1.0.0.jar

pause
