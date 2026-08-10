@echo off
REM ADMIN Management Script
echo ========================================
echo  ADMIN Manager
echo ========================================
echo.
echo Available commands:
echo   1. View users
echo   2. Create user
echo   3. Update user
echo   4. Delete user
echo   5. View roles
echo   6. View audit log
echo   7. View system config
echo   8. Reload config
echo   9. View dashboard
echo   0. Exit
echo.

set /p choice="Enter choice (0-9): "

if "%choice%"=="1" goto users
if "%choice%"=="2" goto create
if "%choice%"=="3" goto update
if "%choice%"=="4" goto delete
if "%choice%"=="5" goto roles
if "%choice%"=="6" goto audit
if "%choice%"=="7" goto config
if "%choice%"=="8" goto reload
if "%choice%"=="9" goto dashboard
if "%choice%"=="0" goto exit

:users
echo Viewing users...
curl http://localhost:8088/api/admin/users
goto menu

:create
set /p username="Enter username: "
set /p password="Enter password: "
set /p email="Enter email: "
echo Creating user %username%...
curl -X POST -H "Content-Type: application/json" -d "{\"username\":\"%username%\",\"password\":\"%password%\",\"email\":\"%email%\"}" http://localhost:8088/api/admin/users
goto menu

:update
set /p userId="Enter user ID: "
set /p email="Enter new email: "
echo Updating user %userId%...
curl -X PUT -H "Content-Type: application/json" -d "{\"email\":\"%email%\"}" http://localhost:8088/api/admin/users/%userId%
goto menu

:delete
set /p userId="Enter user ID: "
echo Deleting user %userId%...
curl -X DELETE http://localhost:8088/api/admin/users/%userId%
goto menu

:roles
echo Viewing roles...
curl http://localhost:8088/api/admin/roles
goto menu

:audit
echo Viewing audit log...
curl http://localhost:8088/api/admin/audit
goto menu

:config
echo Viewing system config...
curl http://localhost:8088/api/admin/system/config
goto menu

:reload
echo Reloading configuration...
curl -X POST http://localhost:8088/api/admin/system/config/reload
goto menu

:dashboard
echo Opening admin dashboard...
start http://localhost:8088/api/admin/dashboard
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
