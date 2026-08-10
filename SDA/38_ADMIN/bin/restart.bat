@echo off
REM Restart ADMIN System
call stop.bat
timeout /t 3
call start.bat
