#!/usr/bin/env python3
"""
Database status checker for Hospital Management System
"""

from app import create_app
from models import db, User, Patient, Service, Appointment, Invoice
from sqlalchemy import text

def check_database():
    """Check database status and content"""
    app = create_app()
    
    with app.app_context():
        print("🗄️  فحص حالة قاعدة البيانات")
        print("=" * 50)
        
        try:
            # Check database connection
            db.session.execute(text('SELECT 1'))
            print("✅ الاتصال بقاعدة البيانات: نجح")
            
            # Check tables and data
            users_count = User.query.count()
            patients_count = Patient.query.count()
            services_count = Service.query.count()
            appointments_count = Appointment.query.count()
            invoices_count = Invoice.query.count()
            
            print(f"\n📊 إحصائيات البيانات:")
            print(f"   👥 المستخدمون: {users_count}")
            print(f"   🏥 المرضى: {patients_count}")
            print(f"   🔧 الخدمات: {services_count}")
            print(f"   📅 المواعيد: {appointments_count}")
            print(f"   🧾 الفواتير: {invoices_count}")
            
            # Show users details
            print(f"\n👤 تفاصيل المستخدمين:")
            users = User.query.all()
            for user in users:
                print(f"   - {user.username} ({user.role}): {user.first_name} {user.last_name}")
            
            # Show patients details
            print(f"\n🏥 تفاصيل المرضى:")
            patients = Patient.query.all()
            for patient in patients:
                age = patient.age if hasattr(patient, 'age') else 'غير محدد'
                print(f"   - {patient.patient_id}: {patient.first_name} {patient.last_name} ({age} سنة)")
            
            # Show services details
            print(f"\n🔧 تفاصيل الخدمات:")
            services = Service.query.all()
            for service in services:
                print(f"   - {service.name}: {service.price:.2f} ريال ({service.category})")
            
            print(f"\n✅ قاعدة البيانات تعمل بشكل صحيح!")
            
        except Exception as e:
            print(f"❌ خطأ في قاعدة البيانات: {str(e)}")
            return False
        
        return True

if __name__ == "__main__":
    check_database()