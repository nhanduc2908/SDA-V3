@echo off
echo Building NOC Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
