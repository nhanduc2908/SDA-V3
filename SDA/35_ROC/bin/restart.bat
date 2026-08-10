@echo off
REM Restart ROC System
call stop.bat
timeout /t 3
call start.bat
