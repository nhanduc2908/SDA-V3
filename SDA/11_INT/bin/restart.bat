@echo off
REM Restart INT Integration System
call stop.bat
timeout /t 3
call start.bat
