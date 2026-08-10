@echo off
REM Restart MON System
call stop.bat
timeout /t 3
call start.bat
