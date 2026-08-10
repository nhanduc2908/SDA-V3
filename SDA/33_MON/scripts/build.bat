@echo off
echo Building MON Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
