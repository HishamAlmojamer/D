#!/usr/bin/env python3
"""
Comprehensive test script for Hospital Management System
"""

import requests
import time
import json
from datetime import datetime

class HospitalSystemTester:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
    def log_test(self, test_name, success, message=""):
        """Log test result"""
        status = "✅" if success else "❌"
        self.test_results.append({
            'name': test_name,
            'success': success,
            'message': message
        })
        print(f"{status} {test_name}")
        if message:
            print(f"   {message}")
    
    def test_server_connection(self):
        """Test if server is running"""
        try:
            response = self.session.get(self.base_url, timeout=5)
            if response.status_code == 200:
                self.log_test("اتصال الخادم", True, f"الخادم يعمل على {self.base_url}")
                return True
            else:
                self.log_test("اتصال الخادم", False, f"رمز الخطأ: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("اتصال الخادم", False, f"خطأ في الاتصال: {str(e)}")
            return False
    
    def test_login_page(self):
        """Test login page accessibility"""
        try:
            response = self.session.get(f"{self.base_url}/login")
            success = response.status_code == 200 and "تسجيل الدخول" in response.text
            self.log_test("صفحة تسجيل الدخول", success)
            return success
        except Exception as e:
            self.log_test("صفحة تسجيل الدخول", False, str(e))
            return False
    
    def test_admin_login(self):
        """Test admin login functionality"""
        try:
            # Get login page first
            login_page = self.session.get(f"{self.base_url}/login")
            
            # Login with admin credentials
            login_data = {
                'username': 'admin',
                'password': 'admin123'
            }
            
            response = self.session.post(f"{self.base_url}/login", data=login_data, allow_redirects=False)
            success = response.status_code in [302, 200]
            self.log_test("تسجيل دخول المدير", success)
            return success
        except Exception as e:
            self.log_test("تسجيل دخول المدير", False, str(e))
            return False
    
    def test_dashboard_access(self):
        """Test dashboard accessibility after login"""
        try:
            response = self.session.get(f"{self.base_url}/dashboard")
            success = response.status_code == 200 and "لوحة التحكم" in response.text
            self.log_test("لوحة التحكم", success)
            return success
        except Exception as e:
            self.log_test("لوحة التحكم", False, str(e))
            return False
    
    def test_patients_page(self):
        """Test patients page"""
        try:
            response = self.session.get(f"{self.base_url}/patients")
            success = response.status_code == 200 and "المرضى" in response.text
            self.log_test("صفحة المرضى", success)
            return success
        except Exception as e:
            self.log_test("صفحة المرضى", False, str(e))
            return False
    
    def test_add_patient_page(self):
        """Test add patient page"""
        try:
            response = self.session.get(f"{self.base_url}/patients/add")
            success = response.status_code == 200 and "إضافة مريض جديد" in response.text
            self.log_test("صفحة إضافة مريض", success)
            return success
        except Exception as e:
            self.log_test("صفحة إضافة مريض", False, str(e))
            return False
    
    def test_appointments_page(self):
        """Test appointments page"""
        try:
            response = self.session.get(f"{self.base_url}/appointments")
            success = response.status_code == 200 and "المواعيد" in response.text
            self.log_test("صفحة المواعيد", success)
            return success
        except Exception as e:
            self.log_test("صفحة المواعيد", False, str(e))
            return False
    
    def test_add_appointment_page(self):
        """Test add appointment page"""
        try:
            response = self.session.get(f"{self.base_url}/appointments/add")
            success = response.status_code == 200 and "حجز موعد جديد" in response.text
            self.log_test("صفحة حجز موعد", success)
            return success
        except Exception as e:
            self.log_test("صفحة حجز موعد", False, str(e))
            return False
    
    def test_invoices_page(self):
        """Test invoices page"""
        try:
            response = self.session.get(f"{self.base_url}/invoices")
            success = response.status_code == 200 and "الفواتير" in response.text
            self.log_test("صفحة الفواتير", success)
            return success
        except Exception as e:
            self.log_test("صفحة الفواتير", False, str(e))
            return False
    
    def test_add_invoice_page(self):
        """Test add invoice page"""
        try:
            response = self.session.get(f"{self.base_url}/invoices/add")
            success = response.status_code == 200 and "إنشاء فاتورة جديدة" in response.text
            self.log_test("صفحة إنشاء فاتورة", success)
            return success
        except Exception as e:
            self.log_test("صفحة إنشاء فاتورة", False, str(e))
            return False
    
    def test_logout(self):
        """Test logout functionality"""
        try:
            response = self.session.get(f"{self.base_url}/logout", allow_redirects=False)
            success = response.status_code in [302, 200]
            self.log_test("تسجيل الخروج", success)
            return success
        except Exception as e:
            self.log_test("تسجيل الخروج", False, str(e))
            return False
    
    def test_doctor_login(self):
        """Test doctor login"""
        try:
            # Login with doctor credentials
            login_data = {
                'username': 'doctor1',
                'password': 'doctor123'
            }
            
            response = self.session.post(f"{self.base_url}/login", data=login_data, allow_redirects=False)
            success = response.status_code in [302, 200]
            self.log_test("تسجيل دخول الطبيب", success)
            return success
        except Exception as e:
            self.log_test("تسجيل دخول الطبيب", False, str(e))
            return False
    
    def test_nurse_login(self):
        """Test nurse login"""
        try:
            # Logout first
            self.session.get(f"{self.base_url}/logout")
            
            # Login with nurse credentials
            login_data = {
                'username': 'nurse1',
                'password': 'nurse123'
            }
            
            response = self.session.post(f"{self.base_url}/login", data=login_data, allow_redirects=False)
            success = response.status_code in [302, 200]
            self.log_test("تسجيل دخول الممرض", success)
            return success
        except Exception as e:
            self.log_test("تسجيل دخول الممرض", False, str(e))
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("🏥 اختبار شامل لنظام إدارة العيادات والمستشفيات")
        print("=" * 60)
        print()
        
        # Basic connectivity tests
        print("📡 اختبارات الاتصال الأساسية:")
        if not self.test_server_connection():
            print("❌ فشل في الاتصال بالخادم - توقف الاختبار")
            return
        
        self.test_login_page()
        print()
        
        # Admin login and navigation tests
        print("👤 اختبارات تسجيل الدخول والتنقل:")
        if self.test_admin_login():
            self.test_dashboard_access()
            self.test_patients_page()
            self.test_add_patient_page()
            self.test_appointments_page()
            self.test_add_appointment_page()
            self.test_invoices_page()
            self.test_add_invoice_page()
        print()
        
        # Different user role tests
        print("🔐 اختبارات أدوار المستخدمين:")
        self.test_doctor_login()
        self.test_nurse_login()
        self.test_logout()
        print()
        
        # Summary
        print("📊 ملخص النتائج:")
        print("=" * 60)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['success'])
        failed_tests = total_tests - passed_tests
        
        print(f"إجمالي الاختبارات: {total_tests}")
        print(f"✅ نجح: {passed_tests}")
        print(f"❌ فشل: {failed_tests}")
        print(f"📈 معدل النجاح: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print("\n❌ الاختبارات الفاشلة:")
            for result in self.test_results:
                if not result['success']:
                    print(f"   - {result['name']}: {result['message']}")
        
        print("\n" + "=" * 60)
        if failed_tests == 0:
            print("🎉 جميع الاختبارات نجحت! النظام جاهز للاستخدام")
        else:
            print("⚠️  بعض الاختبارات فشلت - يرجى مراجعة الأخطاء أعلاه")
        
        print(f"\n🌐 رابط النظام: {self.base_url}")
        print("👤 معلومات تسجيل الدخول:")
        print("   - المدير: admin / admin123")
        print("   - الطبيب: doctor1 / doctor123")
        print("   - الممرض: nurse1 / nurse123")

def main():
    print("انتظار تشغيل الخادم...")
    time.sleep(2)
    
    tester = HospitalSystemTester()
    tester.run_all_tests()

if __name__ == "__main__":
    main()