@echo off
REM ROC Management Script
echo ========================================
echo  ROC Manager
echo ========================================
echo.
echo Available commands:
echo   1. List remote servers
echo   2. Connect to server (SSH)
echo   3. Connect to server (RDP)
echo   4. View active sessions
echo   5. Terminate session
echo   6. Upload file
echo   7. Download file
echo   8. Execute script
echo   9. View audit log
echo   0. Exit
echo.

set /p choice="Enter choice (0-9): "

if "%choice%"=="1" goto list
if "%choice%"=="2" goto ssh
if "%choice%"=="3" goto rdp
if "%choice%"=="4" goto sessions
if "%choice%"=="5" goto terminate
if "%choice%"=="6" goto upload
if "%choice%"=="7" goto download
if "%choice%"=="8" goto execute
if "%choice%"=="9" goto audit
if "%choice%"=="0" goto exit

:list
echo Listing remote servers...
curl http://localhost:8085/api/roc/servers
goto menu

:ssh
set /p serverId="Enter server ID: "
echo Connecting via SSH to %serverId%...
curl -X POST http://localhost:8085/api/roc/sessions/ssh/%serverId%
goto menu

:rdp
set /p serverId="Enter server ID: "
echo Connecting via RDP to %serverId%...
curl -X POST http://localhost:8085/api/roc/sessions/rdp/%serverId%
goto menu

:sessions
echo Listing active sessions...
curl http://localhost:8085/api/roc/sessions
goto menu

:terminate
set /p sessionId="Enter session ID: "
echo Terminating session %sessionId%...
curl -X DELETE http://localhost:8085/api/roc/sessions/%sessionId%
goto menu

:upload
set /p serverId="Enter server ID: "
set /p filePath="Enter file path: "
echo Uploading file to %serverId%...
curl -X POST -F "file=@%filePath%" http://localhost:8085/api/roc/upload/%serverId%
goto menu

:download
set /p serverId="Enter server ID: "
set /p remotePath="Enter remote file path: "
echo Downloading file from %serverId%...
curl -X GET http://localhost:8085/api/roc/download/%serverId%?path=%remotePath%
goto menu

:execute
set /p serverId="Enter server ID: "
set /p scriptId="Enter script ID: "
echo Executing script on %serverId%...
curl -X POST http://localhost:8085/api/roc/execute/%serverId%/%scriptId%
goto menu

:audit
echo Viewing audit log...
curl http://localhost:8085/api/roc/audit
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
