@echo off
REM Cache Management Script
echo ========================================
echo  Cache Manager
echo ========================================
echo.
echo Available commands:
echo   1. View cache statistics
echo   2. Clear cache
echo   3. Clear specific cache region
echo   4. View cache entries
echo   5. Remove cache entry
echo   6. Warm cache
echo   7. Backup cache
echo   8. Restore cache
echo   9. View cache configuration
echo   0. Exit
echo.

set /p choice="Enter choice (0-9): "

if "%choice%"=="1" goto stats
if "%choice%"=="2" goto clear
if "%choice%"=="3" goto clearRegion
if "%choice%"=="4" goto list
if "%choice%"=="5" goto remove
if "%choice%"=="6" goto warm
if "%choice%"=="7" goto backup
if "%choice%"=="8" goto restore
if "%choice%"=="9" goto config
if "%choice%"=="0" goto exit

:stats
echo Viewing cache statistics...
curl http://localhost:8082/api/cache/stats
goto menu

:clear
echo Clearing all cache...
curl -X DELETE http://localhost:8082/api/cache/clear
goto menu

:clearRegion
set /p region="Enter cache region: "
echo Clearing region %region%...
curl -X DELETE http://localhost:8082/api/cache/regions/%region%/clear
goto menu

:list
set /p region="Enter cache region: "
echo Listing cache entries...
curl http://localhost:8082/api/cache/regions/%region%/entries
goto menu

:remove
set /p region="Enter cache region: "
set /p key="Enter cache key: "
echo Removing entry...
curl -X DELETE http://localhost:8082/api/cache/regions/%region%/entries/%key%
goto menu

:warm
echo Warming cache...
curl -X POST http://localhost:8082/api/cache/warm
goto menu

:backup
echo Backing up cache...
curl -X POST http://localhost:8082/api/cache/backup
goto menu

:restore
echo Restoring cache...
curl -X POST http://localhost:8082/api/cache/restore
goto menu

:config
echo Viewing cache configuration...
curl http://localhost:8082/api/cache/config
goto menu

:menu
echo.
echo Press any key to continue...
pause > nul
goto start

:exit
echo Exiting...
pause
