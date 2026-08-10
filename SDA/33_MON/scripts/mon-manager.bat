@echo off
REM Monitoring Management Script
echo ========================================
echo  Monitoring Manager
echo ========================================
echo.
echo Available commands:
echo   1. View dashboard
echo   2. View metrics
echo   3. View alerts
echo   4. Create alert rule
echo   5. Generate report
echo   6. View system health
echo   7. Clear metrics
echo   8. Export data
echo   9. Send test alert
echo   0. Exit
echo.

set /p choice="Enter choice (0-9): "

if "%choice%"=="1" goto dashboard
if "%choice%"=="2" goto metrics
if "%choice%"=="3" goto alerts
if "%choice%"=="4" goto createAlert
if "%choice%"=="5" goto report
if "%choice%"=="6" goto health
if "%choice%"=="7" goto clearMetrics
if "%choice%"=="8" goto export
if "%choice%"=="9" goto testAlert
if "%choice%"=="0" goto exit

:dashboard
echo Opening dashboard...
start http://localhost:8083/api/mon/dashboard
goto menu

:metrics
echo Viewing metrics...
curl http://localhost:8083/api/mon/metrics
goto menu

:alerts
echo Viewing alerts...
curl http://localhost:8083/api/mon/alerts
goto menu

:createAlert
set /p name="Enter alert name: "
set /p condition="Enter condition (e.g., cpu_usage > 80): "
set /p severity="Enter severity (WARNING/CRITICAL): "
echo Creating alert...
curl -X POST http://localhost:8083/api/mon/alerts/rules ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"%name%\",\"condition\":\"%condition%\",\"severity\":\"%severity%\"}"
goto menu

:report
set /p type="Enter report type (system/application/business): "
echo Generating report...
curl -X POST http://localhost:8083/api/mon/reports/generate?type=%type%
goto menu

:health
echo Checking system health...
curl http://localhost:8083/api/mon/health
goto menu

:clearMetrics
echo Clearing old metrics...
curl -X DELETE http://localhost:8083/api/mon/metrics/clear?days=30
goto menu

:export
set /p format="Enter export format (json/csv/excel): "
echo Exporting data...
curl -X GET http://localhost:8083/api/mon/export?format=%format%
goto menu

:testAlert
echo Sending test alert...
curl -X POST http://localhost:8083/api/mon/alerts/test
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
