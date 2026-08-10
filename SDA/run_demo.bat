@echo off
title SDA System - Quick Login
color 0A
echo ========================================
echo         SDA - Smart Data Analysis
echo         Version 3.0.0
echo         10 Roles - Quick Login
echo ========================================
echo.
echo ? DANG NHAP NHANH:
echo    ?? demo_superadmin   | demo123
echo    ?? demo_sysadmin     | demo123
echo    ?? demo_secadmin     | demo123
echo    ??? demo_dba          | demo123
echo    ?? demo_opsmanager   | demo123
echo    ?? demo_teamleader   | demo123
echo    ?? demo_analyst      | demo123
echo    ??? demo_operator     | demo123
echo    ?? demo_user         | demo123
echo    ?? demo_guest        | demo123
echo.
echo Dang khoi dong he thong...
echo.
cd /d %~dp0
python main.py
pause
