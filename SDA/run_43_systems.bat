@echo off
title SDA System - 43 Systems
color 0A
echo ========================================
echo         SDA - Smart Data Analysis
echo         Version 3.0.0
echo         43 Systems Integrated
echo ========================================
echo.
echo ?? Danh sach he thong:
echo    ??? Core Systems: 5
echo    ??? Interface Systems: 4
echo    ??? Security Systems: 6
echo    ?? Data Systems: 4
echo    ?? Document Systems: 5
echo    ?? Workflow Systems: 4
echo    ?? Monitoring Systems: 5
echo    ?? Integration Systems: 3
echo    ??? Admin Systems: 4
echo    ?? Supporting Systems: 3
echo    ?? TOTAL: 43 SYSTEMS
echo.
echo Dang khoi dong he thong...
echo.
cd /d %~dp0
python main.py
pause
