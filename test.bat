@echo off
echo ========================================
echo    اختبار نظام إدارة العيادات والمستشفيات
echo ========================================
echo.

cd /d "%~dp0"
python test_system.py

echo.
pause