@echo off
REM NTS Management Script
echo ========================================
echo  NTS Manager
echo ========================================
echo.
echo Available commands:
echo   1. View NTP status
echo   2. View NTP servers
echo   3. Add NTP server
echo   4. Remove NTP server
echo   5. Force time sync
echo   6. View sync history
echo   7. View alerts
echo   8. View time zones
echo   9. Set system time
echo   0. Exit
echo.

set /p choice="Enter choice (0-9): "

if "%choice%"=="1" goto status
if "%choice%"=="2" goto servers
if "%choice%"=="3" goto add
if "%choice%"=="4" goto remove
if "%choice%"=="5" goto sync
if "%choice%"=="6" goto history
if "%choice%"=="7" goto alerts
if "%choice%"=="8" goto timezones
if "%choice%"=="9" goto settime
if "%choice%"=="0" goto exit

:status
echo Viewing NTP status...
curl http://localhost:8086/api/nts/ntp/status
goto menu

:servers
echo Listing NTP servers...
curl http://localhost:8086/api/nts/ntp/servers
goto menu

:add
set /p address="Enter server address: "
echo Adding NTP server %address%...
curl -X POST -H "Content-Type: application/json" -d "{\"address\":\"%address%\"}" http://localhost:8086/api/nts/ntp/servers
goto menu

:remove
set /p serverId="Enter server ID: "
echo Removing NTP server %serverId%...
curl -X DELETE http://localhost:8086/api/nts/ntp/servers/%serverId%
goto menu

:sync
echo Forcing time sync...
curl -X POST http://localhost:8086/api/nts/sync
goto menu

:history
echo Viewing sync history...
curl http://localhost:8086/api/nts/sync/history
goto menu

:alerts
echo Viewing alerts...
curl http://localhost:8086/api/nts/alerts
goto menu

:timezones
echo Viewing time zones...
curl http://localhost:8086/api/nts/timezones
goto menu

:settime
set /p time="Enter time (yyyy-MM-dd HH:mm:ss): "
echo Setting system time to %time%...
curl -X POST -H "Content-Type: application/json" -d "{\"time\":\"%time%\"}" http://localhost:8086/api/nts/system/time
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
