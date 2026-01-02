#!/usr/bin/env python3
"""
Test script for Hospital Management System
"""

import requests
import time

def test_system():
    """Test the hospital management system"""
    base_url = "http://localhost:5000"
    
    print("🏥 اختبار نظام إدارة العيادات والمستشفيات")
    print("=" * 50)
    
    # Test 1: Check if server is running
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ الخادم يعمل بنجاح")
            print(f"   الرابط: {base_url}")
        else:
            print(f"❌ خطأ في الخادم: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ لا يمكن الوصول للخادم: {e}")
        return False
    
    # Test 2: Check login page
    try:
        response = requests.get(f"{base_url}/login", timeout=5)
        if response.status_code == 200:
            print("✅ صفحة تسجيل الدخول تعمل")
        else:
            print(f"❌ خطأ في صفحة تسجيل الدخول: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ خطأ في الوصول لصفحة تسجيل الدخول: {e}")
    
    # Test 3: Test login functionality
    try:
        session = requests.Session()
        
        # Get login page to get CSRF token if needed
        login_page = session.get(f"{base_url}/login")
        
        # Try to login with admin credentials
        login_data = {
            'username': 'admin',
            'password': 'admin123'
        }
        
        response = session.post(f"{base_url}/login", data=login_data, allow_redirects=False)
        
        if response.status_code in [302, 200]:  # Redirect or success
            print("✅ تسجيل الدخول يعمل")
            
            # Test dashboard access
            dashboard_response = session.get(f"{base_url}/dashboard")
            if dashboard_response.status_code == 200:
                print("✅ لوحة التحكم تعمل")
            else:
                print(f"❌ خطأ في لوحة التحكم: {dashboard_response.status_code}")
                
        else:
            print(f"❌ خطأ في تسجيل الدخول: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ خطأ في اختبار تسجيل الدخول: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 انتهى الاختبار!")
    print("\nمعلومات تسجيل الدخول:")
    print("- المدير: admin / admin123")
    print("- الطبيب: doctor1 / doctor123")
    print("- الممرض: nurse1 / nurse123")
    print(f"\nرابط النظام: {base_url}")
    
    return True

if __name__ == "__main__":
    # Wait a moment for server to fully start
    print("انتظار تشغيل الخادم...")
    time.sleep(2)
    
    test_system()