@echo off
echo Building ROC Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
