@echo off
REM Restart NTS System
call stop.bat
timeout /t 3
call start.bat
