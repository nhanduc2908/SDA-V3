@echo off
chcp 65001 > nul
title SDA System
color 0A
echo ========================================
echo         SDA - Smart Data Analysis
echo         Version 3.0.0
echo ========================================
echo.
echo Dang khoi dong...
echo.
cd /d %~dp0
python main.py
pause
