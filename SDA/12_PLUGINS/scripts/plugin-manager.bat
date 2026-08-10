@echo off
REM Plugin Management Script
echo ========================================
echo  Plugin Manager
echo ========================================
echo.
echo Available commands:
echo   1. List plugins
echo   2. Install plugin
echo   3. Uninstall plugin
echo   4. Update plugin
echo   5. Enable plugin
echo   6. Disable plugin
echo   7. Reload plugins
echo   8. Show plugin info
echo   9. Exit
echo.

set /p choice="Enter choice (1-9): "

if "%choice%"=="1" goto list
if "%choice%"=="2" goto install
if "%choice%"=="3" goto uninstall
if "%choice%"=="4" goto update
if "%choice%"=="5" goto enable
if "%choice%"=="6" goto disable
if "%choice%"=="7" goto reload
if "%choice%"=="8" goto info
if "%choice%"=="9" goto exit

:list
echo Listing all plugins...
curl http://localhost:8080/api/plugins/plugins
goto menu

:install
set /p plugin="Enter plugin ID: "
echo Installing plugin %plugin%...
curl -X POST http://localhost:8080/api/plugins/plugins/%plugin%/install
goto menu

:uninstall
set /p plugin="Enter plugin ID: "
echo Uninstalling plugin %plugin%...
curl -X DELETE http://localhost:8080/api/plugins/plugins/%plugin%
goto menu

:update
set /p plugin="Enter plugin ID: "
echo Updating plugin %plugin%...
curl -X PUT http://localhost:8080/api/plugins/plugins/%plugin%/update
goto menu

:enable
set /p plugin="Enter plugin ID: "
echo Enabling plugin %plugin%...
curl -X POST http://localhost:8080/api/plugins/plugins/%plugin%/enable
goto menu

:disable
set /p plugin="Enter plugin ID: "
echo Disabling plugin %plugin%...
curl -X POST http://localhost:8080/api/plugins/plugins/%plugin%/disable
goto menu

:reload
echo Reloading all plugins...
curl -X POST http://localhost:8080/api/plugins/plugins/reload
goto menu

:info
set /p plugin="Enter plugin ID: "
echo Getting plugin info...
curl http://localhost:8080/api/plugins/plugins/%plugin%
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
