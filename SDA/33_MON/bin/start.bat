@echo off
REM Start MON System
echo ========================================
echo  MON Monitoring System
echo  Module: 33_MON
echo ========================================
echo.
echo Starting Monitoring Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx1024m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\mon-system-1.0.0.jar

pause
