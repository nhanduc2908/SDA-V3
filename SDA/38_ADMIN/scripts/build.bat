@echo off
echo Building ADMIN Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
