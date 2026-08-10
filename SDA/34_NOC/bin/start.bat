@echo off
REM Start NOC System
echo ========================================
echo  NOC Network Operations Center
echo  Module: 34_NOC
echo ========================================
echo.
echo Starting NOC Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx2048m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\noc-system-1.0.0.jar

pause
