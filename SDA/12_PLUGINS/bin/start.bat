@echo off
REM Start PLUGINS System
echo ========================================
echo  PLUGINS System
echo  Module: 12_PLUGINS
echo ========================================
echo.
echo Starting Plugins Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx1024m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\plugins-system-1.0.0.jar

pause
