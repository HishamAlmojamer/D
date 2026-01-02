@echo off
chcp 65001 >nul
title نظام إدارة العيادات والمستشفيات

:menu
cls
echo.
echo ========================================
echo    نظام إدارة العيادات والمستشفيات
echo ========================================
echo.
echo اختر العملية المطلوبة:
echo.
echo 1. تشغيل النظام
echo 2. اختبار النظام (سريع)
echo 3. اختبار النظام (شامل)
echo 4. فحص قاعدة البيانات
echo 5. إعادة تهيئة قاعدة البيانات
echo 6. عرض معلومات النظام
echo 7. فتح النظام في المتصفح
echo 8. خروج
echo.
set /p choice="أدخل رقم الخيار (1-8): "

if "%choice%"=="1" goto run_system
if "%choice%"=="2" goto test_quick
if "%choice%"=="3" goto test_comprehensive
if "%choice%"=="4" goto check_db
if "%choice%"=="5" goto reset_db
if "%choice%"=="6" goto show_info
if "%choice%"=="7" goto open_browser
if "%choice%"=="8" goto exit

echo خيار غير صحيح!
pause
goto menu

:run_system
cls
echo ========================================
echo         تشغيل النظام
echo ========================================
echo.
echo جاري تشغيل النظام...
echo.
echo للوصول للنظام: http://localhost:5000
echo للإيقاف: اضغط Ctrl+C
echo.
cd /d "%~dp0"
python app.py
pause
goto menu

:test_quick
cls
echo ========================================
echo         اختبار سريع
echo ========================================
echo.
cd /d "%~dp0"
python test_system.py
echo.
pause
goto menu

:test_comprehensive
cls
echo ========================================
echo         اختبار شامل
echo ========================================
echo.
cd /d "%~dp0"
python comprehensive_test.py
echo.
pause
goto menu

:check_db
cls
echo ========================================
echo       فحص قاعدة البيانات
echo ========================================
echo.
cd /d "%~dp0"
python check_database.py
echo.
pause
goto menu

:reset_db
cls
echo ========================================
echo     إعادة تهيئة قاعدة البيانات
echo ========================================
echo.
echo تحذير: سيتم حذف جميع البيانات الحالية!
set /p confirm="هل أنت متأكد؟ (y/n): "
if /i "%confirm%"=="y" (
    echo.
    echo جاري حذف قاعدة البيانات القديمة...
    if exist "instance\hospital.db" del "instance\hospital.db"
    echo جاري إنشاء قاعدة بيانات جديدة...
    cd /d "%~dp0"
    python init_db.py
    echo.
    echo تم إعادة تهيئة قاعدة البيانات بنجاح!
) else (
    echo تم إلغاء العملية.
)
echo.
pause
goto menu

:show_info
cls
echo ========================================
echo        معلومات النظام
echo ========================================
echo.
echo 🏥 نظام إدارة العيادات والمستشفيات
echo 📅 الإصدار: 1.0.0
echo 📅 التاريخ: 24 يوليو 2025
echo.
echo 🌐 رابط النظام: http://localhost:5000
echo 📁 مجلد النظام: %~dp0
echo.
echo 👤 معلومات تسجيل الدخول:
echo    - المدير: admin / admin123
echo    - الطبيب: doctor1 / doctor123
echo    - الممرض: nurse1 / nurse123
echo.
echo 📋 الوحدات المتاحة:
echo    ✅ إدارة المرضى
echo    ✅ إدارة المواعيد
echo    ✅ إدارة الفواتير
echo    ✅ إدارة المستخدمين
echo    ✅ إدارة الخدمات
echo.
echo 🛠️ ملفات التشغيل:
echo    - run.bat: تشغيل سريع
echo    - test.bat: اختبار سريع
echo    - start_system.bat: هذا الملف
echo.
pause
goto menu

:open_browser
cls
echo ========================================
echo       فتح النظام في المتصفح
echo ========================================
echo.
echo جاري فتح المتصفح...
start http://localhost:5000
echo.
echo إذا لم يفتح المتصفح تلقائياً، انسخ الرابط التالي:
echo http://localhost:5000
echo.
pause
goto menu

:exit
cls
echo.
echo شكراً لاستخدام نظام إدارة العيادات والمستشفيات!
echo.
pause
exit