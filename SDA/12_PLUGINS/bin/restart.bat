@echo off
REM Restart PLUGINS System
call stop.bat
timeout /t 3
call start.bat
