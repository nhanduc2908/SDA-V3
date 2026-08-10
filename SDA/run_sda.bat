@echo off
chcp 65001 > nul
title SDA System
color 0A
echo ============================================================
echo                  SDA - Smart Data Analysis
echo                  Version 3.0.0 - 10 Roles
echo ============================================================
echo.
echo ?? DEMO ACCOUNTS (password: demo123):
echo    ?? demo_superadmin  - Super Admin
echo    ?? demo_sysadmin    - System Admin
echo    ?? demo_secadmin    - Security Admin
echo    ??? demo_dba         - DBA
echo    ?? demo_opsmanager  - Ops Manager
echo    ?? demo_teamleader  - Team Leader
echo    ?? demo_analyst     - Analyst
echo    ??? demo_operator    - Operator
echo    ?? demo_user        - User
echo    ?? demo_guest       - Guest
echo.
echo Dang khoi dong he thong...
echo.
cd /d %~dp0
python main.py
pause
