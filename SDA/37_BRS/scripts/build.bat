@echo off
echo Building BRS Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
