@echo off
REM Restart CACHE System
call stop.bat
timeout /t 3
call start.bat
