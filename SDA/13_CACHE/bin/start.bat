@echo off
REM Start CACHE System
echo ========================================
echo  CACHE System
echo  Module: 13_CACHE
echo ========================================
echo.
echo Starting Cache Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx2048m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\cache-system-1.0.0.jar

pause
