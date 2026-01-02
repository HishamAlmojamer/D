#!/usr/bin/env python3
"""
Database initialization script for Hospital Management System
"""

from app import create_app
from models import db, User, Patient, Service
from datetime import datetime, date

def init_database():
    """Initialize the database with sample data"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        print("Creating database tables...")
        db.create_all()
        
        # Create admin user
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@hospital.com',
                first_name='مدير',
                last_name='النظام',
                role='admin',
                phone='0501234567'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            print("Created admin user: admin / admin123")
        
        # Create sample doctor
        doctor = User.query.filter_by(username='doctor1').first()
        if not doctor:
            doctor = User(
                username='doctor1',
                email='doctor@hospital.com',
                first_name='أحمد',
                last_name='محمد',
                role='doctor',
                specialization='طب عام',
                license_number='DOC001',
                phone='0501234568'
            )
            doctor.set_password('doctor123')
            db.session.add(doctor)
            print("Created doctor user: doctor1 / doctor123")
        
        # Create sample nurse
        nurse = User.query.filter_by(username='nurse1').first()
        if not nurse:
            nurse = User(
                username='nurse1',
                email='nurse@hospital.com',
                first_name='فاطمة',
                last_name='علي',
                role='nurse',
                phone='0501234569'
            )
            nurse.set_password('nurse123')
            db.session.add(nurse)
            print("Created nurse user: nurse1 / nurse123")
        
        # Create sample services
        services_data = [
            {'name': 'استشارة طبية', 'description': 'استشارة طبية عامة', 'price': 150.00, 'category': 'استشارات'},
            {'name': 'فحص شامل', 'description': 'فحص طبي شامل', 'price': 300.00, 'category': 'فحوصات'},
            {'name': 'تحليل دم شامل', 'description': 'تحليل دم كامل مع الفيتامينات', 'price': 200.00, 'category': 'مختبر'},
            {'name': 'أشعة سينية', 'description': 'أشعة سينية للصدر', 'price': 120.00, 'category': 'أشعة'},
            {'name': 'تخطيط قلب', 'description': 'رسم قلب كهربائي', 'price': 100.00, 'category': 'فحوصات'},
            {'name': 'قياس ضغط الدم', 'description': 'قياس ضغط الدم والنبض', 'price': 50.00, 'category': 'فحوصات'},
            {'name': 'حقنة عضلية', 'description': 'إعطاء حقنة في العضل', 'price': 30.00, 'category': 'علاج'},
            {'name': 'تضميد جرح', 'description': 'تنظيف وتضميد الجروح', 'price': 80.00, 'category': 'علاج'},
        ]
        
        for service_data in services_data:
            service = Service.query.filter_by(name=service_data['name']).first()
            if not service:
                service = Service(**service_data)
                db.session.add(service)
        
        print("Created sample services")
        
        # Create sample patients
        patients_data = [
            {
                'first_name': 'محمد',
                'last_name': 'أحمد',
                'date_of_birth': date(1985, 5, 15),
                'gender': 'male',
                'phone': '0501111111',
                'email': 'mohammed@example.com',
                'address': 'الرياض، حي النخيل',
                'blood_type': 'O+',
                'emergency_contact': 'سارة أحمد',
                'emergency_phone': '0502222222'
            },
            {
                'first_name': 'فاطمة',
                'last_name': 'علي',
                'date_of_birth': date(1990, 8, 22),
                'gender': 'female',
                'phone': '0503333333',
                'email': 'fatima@example.com',
                'address': 'جدة، حي الصفا',
                'blood_type': 'A+',
                'allergies': 'حساسية من البنسلين',
                'emergency_contact': 'علي محمد',
                'emergency_phone': '0504444444'
            },
            {
                'first_name': 'عبدالله',
                'last_name': 'سالم',
                'date_of_birth': date(1978, 12, 10),
                'gender': 'male',
                'phone': '0505555555',
                'address': 'الدمام، حي الشاطئ',
                'blood_type': 'B+',
                'medical_history': 'مرض السكري النوع الثاني',
                'insurance_number': 'INS123456',
                'insurance_provider': 'شركة التأمين الطبي'
            }
        ]
        
        for i, patient_data in enumerate(patients_data, 1):
            patient_id = f"P{i:06d}"
            patient = Patient.query.filter_by(patient_id=patient_id).first()
            if not patient:
                patient_data['patient_id'] = patient_id
                patient = Patient(**patient_data)
                db.session.add(patient)
        
        print("Created sample patients")
        
        # Commit all changes
        db.session.commit()
        print("Database initialization completed successfully!")
        
        # Print summary
        print("\n" + "="*50)
        print("HOSPITAL MANAGEMENT SYSTEM - DATABASE INITIALIZED")
        print("="*50)
        print("Default Users:")
        print("- Admin: admin / admin123")
        print("- Doctor: doctor1 / doctor123") 
        print("- Nurse: nurse1 / nurse123")
        print(f"- Total Users: {User.query.count()}")
        print(f"- Total Patients: {Patient.query.count()}")
        print(f"- Total Services: {Service.query.count()}")
        print("="*50)

if __name__ == '__main__':
    init_database()