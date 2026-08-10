@echo off
echo Building CACHE Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
