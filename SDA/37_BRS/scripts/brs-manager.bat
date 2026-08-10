@echo off
REM BRS Management Script
echo ========================================
echo  BRS Manager
echo ========================================
echo.
echo Available commands:
echo   1. View backup jobs
echo   2. Create backup
echo   3. Restore backup
echo   4. View backup policies
echo   5. Create policy
echo   6. View storage locations
echo   7. Clean old backups
echo   8. View alerts
echo   9. View reports
echo   0. Exit
echo.

set /p choice="Enter choice (0-9): "

if "%choice%"=="1" goto jobs
if "%choice%"=="2" goto backup
if "%choice%"=="3" goto restore
if "%choice%"=="4" goto policies
if "%choice%"=="5" goto createPolicy
if "%choice%"=="6" goto storage
if "%choice%"=="7" goto clean
if "%choice%"=="8" goto alerts
if "%choice%"=="9" goto reports
if "%choice%"=="0" goto exit

:jobs
echo Viewing backup jobs...
curl http://localhost:8087/api/brs/backup/jobs
goto menu

:backup
set /p policyId="Enter policy ID: "
echo Creating backup...
curl -X POST http://localhost:8087/api/brs/backup/%policyId%
goto menu

:restore
set /p backupId="Enter backup ID: "
echo Restoring backup...
curl -X POST http://localhost:8087/api/brs/restore/%backupId%
goto menu

:policies
echo Viewing backup policies...
curl http://localhost:8087/api/brs/policies
goto menu

:createPolicy
set /p name="Enter policy name: "
echo Creating policy...
curl -X POST -H "Content-Type: application/json" -d "{\"name\":\"%name%\"}" http://localhost:8087/api/brs/policies
goto menu

:storage
echo Viewing storage locations...
curl http://localhost:8087/api/brs/storage
goto menu

:clean
echo Cleaning old backups...
curl -X POST http://localhost:8087/api/brs/backup/clean
goto menu

:alerts
echo Viewing alerts...
curl http://localhost:8087/api/brs/alerts
goto menu

:reports
echo Viewing reports...
curl http://localhost:8087/api/brs/reports
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
