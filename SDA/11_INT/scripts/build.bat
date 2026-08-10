@echo off
echo Building INT Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
