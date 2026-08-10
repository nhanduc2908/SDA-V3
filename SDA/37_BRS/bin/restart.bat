@echo off
REM Restart BRS System
call stop.bat
timeout /t 3
call start.bat
