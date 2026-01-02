from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_migrate import Migrate
from config import Config
from models import db, User, Patient, Appointment, MedicalRecord, Invoice, InvoiceItem, Payment, Service
from datetime import datetime, date
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    migrate = Migrate(app, db)
    
    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'يرجى تسجيل الدخول للوصول إلى هذه الصفحة.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Routes
    @app.route('/')
    def index():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        return render_template('index.html')
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            user = User.query.filter_by(username=username).first()
            
            if user and user.check_password(password) and user.is_active:
                login_user(user)
                next_page = request.args.get('next')
                return redirect(next_page) if next_page else redirect(url_for('dashboard'))
            else:
                flash('اسم المستخدم أو كلمة المرور غير صحيحة', 'error')
        
        return render_template('auth/login.html')
    
    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('تم تسجيل الخروج بنجاح', 'success')
        return redirect(url_for('index'))
    
    @app.route('/dashboard')
    @login_required
    def dashboard():
        # إحصائيات سريعة
        total_patients = Patient.query.filter_by(is_active=True).count()
        today_appointments = Appointment.query.filter(
            Appointment.appointment_date >= datetime.now().date(),
            Appointment.appointment_date < datetime.now().date().replace(day=datetime.now().date().day + 1)
        ).count()
        pending_invoices = Invoice.query.filter_by(status='pending').count()
        
        # المواعيد القادمة
        upcoming_appointments = Appointment.query.filter(
            Appointment.appointment_date >= datetime.now(),
            Appointment.status == 'scheduled'
        ).order_by(Appointment.appointment_date).limit(5).all()
        
        return render_template('dashboard.html', 
                             total_patients=total_patients,
                             today_appointments=today_appointments,
                             pending_invoices=pending_invoices,
                             upcoming_appointments=upcoming_appointments)
    
    # Patient routes
    @app.route('/patients')
    @login_required
    def patients():
        page = request.args.get('page', 1, type=int)
        search = request.args.get('search', '')
        
        query = Patient.query.filter_by(is_active=True)
        if search:
            query = query.filter(
                db.or_(
                    Patient.first_name.contains(search),
                    Patient.last_name.contains(search),
                    Patient.patient_id.contains(search)
                )
            )
        
        patients = query.order_by(Patient.created_at.desc()).paginate(
            page=page, per_page=10, error_out=False
        )
        
        return render_template('patients/list.html', patients=patients, search=search)
    
    @app.route('/patients/add', methods=['GET', 'POST'])
    @login_required
    def add_patient():
        if request.method == 'POST':
            # Generate patient ID
            last_patient = Patient.query.order_by(Patient.id.desc()).first()
            patient_id = f"P{(last_patient.id + 1):06d}" if last_patient else "P000001"
            
            patient = Patient(
                patient_id=patient_id,
                first_name=request.form['first_name'],
                last_name=request.form['last_name'],
                date_of_birth=datetime.strptime(request.form['date_of_birth'], '%Y-%m-%d').date(),
                gender=request.form['gender'],
                phone=request.form.get('phone'),
                email=request.form.get('email'),
                address=request.form.get('address'),
                emergency_contact=request.form.get('emergency_contact'),
                emergency_phone=request.form.get('emergency_phone'),
                blood_type=request.form.get('blood_type'),
                allergies=request.form.get('allergies'),
                medical_history=request.form.get('medical_history'),
                insurance_number=request.form.get('insurance_number'),
                insurance_provider=request.form.get('insurance_provider')
            )
            
            db.session.add(patient)
            db.session.commit()
            flash('تم إضافة المريض بنجاح', 'success')
            return redirect(url_for('patients'))
        
        return render_template('patients/add.html')
    
    @app.route('/patients/<int:id>')
    @login_required
    def patient_detail(id):
        patient = Patient.query.get_or_404(id)
        appointments = Appointment.query.filter_by(patient_id=id).order_by(Appointment.appointment_date.desc()).all()
        medical_records = MedicalRecord.query.filter_by(patient_id=id).order_by(MedicalRecord.visit_date.desc()).all()
        invoices = Invoice.query.filter_by(patient_id=id).order_by(Invoice.created_at.desc()).all()
        
        return render_template('patients/detail.html', 
                             patient=patient, 
                             appointments=appointments,
                             medical_records=medical_records,
                             invoices=invoices)
    
    # Appointment routes
    @app.route('/appointments')
    @login_required
    def appointments():
        page = request.args.get('page', 1, type=int)
        date_filter = request.args.get('date', '')
        status_filter = request.args.get('status', '')
        
        query = Appointment.query
        
        if date_filter:
            filter_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
            query = query.filter(db.func.date(Appointment.appointment_date) == filter_date)
        
        if status_filter:
            query = query.filter_by(status=status_filter)
        
        appointments = query.order_by(Appointment.appointment_date.desc()).paginate(
            page=page, per_page=10, error_out=False
        )
        
        return render_template('appointments/list.html', 
                             appointments=appointments, 
                             date_filter=date_filter,
                             status_filter=status_filter)
    
    @app.route('/appointments/add', methods=['GET', 'POST'])
    @login_required
    def add_appointment():
        if request.method == 'POST':
            appointment = Appointment(
                patient_id=request.form['patient_id'],
                doctor_id=request.form['doctor_id'],
                appointment_date=datetime.strptime(request.form['appointment_date'], '%Y-%m-%dT%H:%M'),
                duration=int(request.form.get('duration', 30)),
                appointment_type=request.form['appointment_type'],
                notes=request.form.get('notes')
            )
            
            db.session.add(appointment)
            db.session.commit()
            flash('تم إضافة الموعد بنجاح', 'success')
            return redirect(url_for('appointments'))
        
        patients = Patient.query.filter_by(is_active=True).all()
        doctors = User.query.filter_by(role='doctor', is_active=True).all()
        
        return render_template('appointments/add.html', patients=patients, doctors=doctors)
    
    # Invoice routes
    @app.route('/invoices')
    @login_required
    def invoices():
        page = request.args.get('page', 1, type=int)
        status_filter = request.args.get('status', '')
        
        query = Invoice.query
        if status_filter:
            query = query.filter_by(status=status_filter)
        
        invoices = query.order_by(Invoice.created_at.desc()).paginate(
            page=page, per_page=10, error_out=False
        )
        
        return render_template('invoices/list.html', invoices=invoices, status_filter=status_filter)
    
    @app.route('/invoices/add', methods=['GET', 'POST'])
    @login_required
    def add_invoice():
        if request.method == 'POST':
            # Generate invoice number
            last_invoice = Invoice.query.order_by(Invoice.id.desc()).first()
            invoice_number = f"INV{(last_invoice.id + 1):06d}" if last_invoice else "INV000001"
            
            invoice = Invoice(
                invoice_number=invoice_number,
                patient_id=request.form['patient_id'],
                due_date=datetime.strptime(request.form['due_date'], '%Y-%m-%d') if request.form.get('due_date') else None,
                total_amount=0,  # Will be calculated from items
                notes=request.form.get('notes'),
                created_by=current_user.id
            )
            
            db.session.add(invoice)
            db.session.flush()  # To get the invoice ID
            
            # Add invoice items
            total = 0
            items_data = request.form.getlist('items')
            for item_data in items_data:
                if item_data:  # Skip empty items
                    parts = item_data.split('|')
                    if len(parts) >= 3:
                        description = parts[0]
                        quantity = int(parts[1])
                        unit_price = float(parts[2])
                        total_price = quantity * unit_price
                        total += total_price
                        
                        item = InvoiceItem(
                            invoice_id=invoice.id,
                            description=description,
                            quantity=quantity,
                            unit_price=unit_price,
                            total_price=total_price
                        )
                        db.session.add(item)
            
            invoice.total_amount = total
            db.session.commit()
            flash('تم إنشاء الفاتورة بنجاح', 'success')
            return redirect(url_for('invoices'))
        
        patients = Patient.query.filter_by(is_active=True).all()
        services = Service.query.filter_by(is_active=True).all()
        
        return render_template('invoices/add.html', patients=patients, services=services)
    
    # API routes for AJAX
    @app.route('/api/patients/search')
    @login_required
    def api_patients_search():
        query = request.args.get('q', '')
        patients = Patient.query.filter(
            db.or_(
                Patient.first_name.contains(query),
                Patient.last_name.contains(query),
                Patient.patient_id.contains(query)
            ),
            Patient.is_active == True
        ).limit(10).all()
        
        return jsonify([{
            'id': p.id,
            'patient_id': p.patient_id,
            'name': p.full_name
        } for p in patients])
    
    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
        
        # Create default admin user if not exists
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@hospital.com',
                first_name='مدير',
                last_name='النظام',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("تم إنشاء المستخدم الافتراضي: admin / admin123")
    
    app.run(debug=True, host='0.0.0.0', port=5000)