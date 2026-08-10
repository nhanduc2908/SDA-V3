@echo off
echo Building PLUGINS Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
