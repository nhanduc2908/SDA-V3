@echo off
REM Restart NOC System
call stop.bat
timeout /t 3
call start.bat
