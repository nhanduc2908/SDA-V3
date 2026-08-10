@echo off
echo Building NTS Module...
echo ================================
mvn clean package -DskipTests
echo.
echo Build completed.
pause
