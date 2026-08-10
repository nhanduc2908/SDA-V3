@echo off
REM Start INT Integration System
echo ========================================
echo  INT Integration System
echo  Module: 11_INT
echo ========================================
echo.
echo Starting INT Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx1024m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\int-system-1.0.0.jar

pause
