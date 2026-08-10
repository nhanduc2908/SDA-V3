@echo off
REM Start ROC System
echo ========================================
echo  ROC Remote Operations Center
echo  Module: 35_ROC
echo ========================================
echo.
echo Starting ROC Service...
echo.

set JAVA_OPTS=-Xms512m -Xmx2048m -Dspring.profiles.active=production

java %JAVA_OPTS% -jar target\roc-system-1.0.0.jar

pause
