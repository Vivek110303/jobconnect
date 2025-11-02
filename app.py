from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///jobconnect.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please login to access this page.'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # candidate, employer, admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    jobs_posted = db.relationship('Job', backref='employer', lazy=True, foreign_keys='Job.employer_id')
    applications = db.relationship('Application', backref='candidate', lazy=True)

class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    company = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    skills_required = db.Column(db.Text, nullable=False)
    salary = db.Column(db.String(50))
    posted_date = db.Column(db.DateTime, default=datetime.utcnow)
    employer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    is_approved = db.Column(db.Boolean, default=False)
    
    # Relationships
    applications = db.relationship('Application', backref='job', lazy=True, cascade='all, delete-orphan')

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    candidate_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job.id'), nullable=False)
    cover_letter = db.Column(db.Text)
    resume_filename = db.Column(db.String(200))
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')  # pending, reviewed, accepted, rejected
    
    __table_args__ = (db.UniqueConstraint('candidate_id', 'job_id', name='unique_application'),)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Routes
@app.route('/')
def index():
    jobs = Job.query.filter_by(is_approved=True).order_by(Job.posted_date.desc()).limit(6).all()
    return render_template('index.html', jobs=jobs)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        name = request.form.get('name')
        role = request.form.get('role')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists!', 'danger')
            return redirect(url_for('register'))
        
        user = User(
            email=email,
            password_hash=generate_password_hash(password),
            name=name,
            role=role
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            
            if user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif user.role == 'employer':
                return redirect(url_for('employer_dashboard'))
            else:
                return redirect(url_for('candidate_dashboard'))
        else:
            flash('Invalid email or password!', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/jobs')
def job_list():
    category = request.args.get('category', '')
    location = request.args.get('location', '')
    search = request.args.get('search', '')
    
    query = Job.query.filter_by(is_approved=True)
    
    if category:
        query = query.filter(Job.category.ilike(f'%{category}%'))
    if location:
        query = query.filter(Job.location.ilike(f'%{location}%'))
    if search:
        query = query.filter(
            db.or_(
                Job.title.ilike(f'%{search}%'),
                Job.description.ilike(f'%{search}%'),
                Job.company.ilike(f'%{search}%')
            )
        )
    
    jobs = query.order_by(Job.posted_date.desc()).all()
    categories = db.session.query(Job.category).distinct().all()
    locations = db.session.query(Job.location).distinct().all()
    
    return render_template('job_list.html', jobs=jobs, categories=categories, locations=locations)

@app.route('/jobs/<int:job_id>')
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    has_applied = False
    if current_user.is_authenticated and current_user.role == 'candidate':
        has_applied = Application.query.filter_by(candidate_id=current_user.id, job_id=job_id).first() is not None
    return render_template('job_detail.html', job=job, has_applied=has_applied)

@app.route('/jobs/<int:job_id>/apply', methods=['POST'])
@login_required
def apply_job(job_id):
    if current_user.role != 'candidate':
        flash('Only candidates can apply for jobs!', 'danger')
        return redirect(url_for('job_detail', job_id=job_id))
    
    job = Job.query.get_or_404(job_id)
    
    # Check if already applied
    existing = Application.query.filter_by(candidate_id=current_user.id, job_id=job_id).first()
    if existing:
        flash('You have already applied for this job!', 'warning')
        return redirect(url_for('job_detail', job_id=job_id))
    
    cover_letter = request.form.get('cover_letter', '')
    resume = request.files.get('resume')
    
    resume_filename = None
    if resume and resume.filename and allowed_file(resume.filename):
        filename = secure_filename(resume.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        resume_filename = f"{current_user.id}_{timestamp}_{filename}"
        resume.save(os.path.join(app.config['UPLOAD_FOLDER'], resume_filename))
    
    application = Application(
        candidate_id=current_user.id,
        job_id=job_id,
        cover_letter=cover_letter,
        resume_filename=resume_filename,
        status='pending'
    )
    
    db.session.add(application)
    db.session.commit()
    
    flash('Application submitted successfully!', 'success')
    return redirect(url_for('job_detail', job_id=job_id))

@app.route('/uploads/<filename>')
@login_required
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Candidate Dashboard
@app.route('/candidate/dashboard')
@login_required
def candidate_dashboard():
    if current_user.role != 'candidate':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    applications = Application.query.filter_by(candidate_id=current_user.id).order_by(Application.applied_date.desc()).all()
    accepted_count = len([app for app in applications if app.status == 'accepted'])
    pending_count = len([app for app in applications if app.status == 'pending'])
    return render_template('candidate_dashboard.html', applications=applications, 
                         accepted_count=accepted_count, pending_count=pending_count)

# Employer Dashboard
@app.route('/employer/dashboard')
@login_required
def employer_dashboard():
    if current_user.role != 'employer':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    jobs = Job.query.filter_by(employer_id=current_user.id).order_by(Job.posted_date.desc()).all()
    return render_template('employer_dashboard.html', jobs=jobs)

@app.route('/employer/post-job', methods=['GET', 'POST'])
@login_required
def post_job():
    if current_user.role != 'employer':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        job = Job(
            title=request.form.get('title'),
            description=request.form.get('description'),
            company=request.form.get('company'),
            location=request.form.get('location'),
            category=request.form.get('category'),
            skills_required=request.form.get('skills_required'),
            salary=request.form.get('salary'),
            employer_id=current_user.id,
            is_approved=False  # Admin needs to approve
        )
        db.session.add(job)
        db.session.commit()
        flash('Job posted successfully! It will be visible after admin approval.', 'success')
        return redirect(url_for('employer_dashboard'))
    
    return render_template('post_job.html')

@app.route('/employer/edit-job/<int:job_id>', methods=['GET', 'POST'])
@login_required
def edit_job(job_id):
    job = Job.query.get_or_404(job_id)
    
    if current_user.role != 'employer' or job.employer_id != current_user.id:
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        job.title = request.form.get('title')
        job.description = request.form.get('description')
        job.company = request.form.get('company')
        job.location = request.form.get('location')
        job.category = request.form.get('category')
        job.skills_required = request.form.get('skills_required')
        job.salary = request.form.get('salary')
        job.is_approved = False  # Re-approval needed after edit
        
        db.session.commit()
        flash('Job updated successfully! It will be visible after admin approval.', 'success')
        return redirect(url_for('employer_dashboard'))
    
    return render_template('edit_job.html', job=job)

@app.route('/employer/delete-job/<int:job_id>', methods=['POST'])
@login_required
def delete_job(job_id):
    job = Job.query.get_or_404(job_id)
    
    if current_user.role != 'employer' or job.employer_id != current_user.id:
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    db.session.delete(job)
    db.session.commit()
    flash('Job deleted successfully!', 'success')
    return redirect(url_for('employer_dashboard'))

@app.route('/employer/job/<int:job_id>/applicants')
@login_required
def view_applicants(job_id):
    job = Job.query.get_or_404(job_id)
    
    if current_user.role != 'employer' or job.employer_id != current_user.id:
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    applications = Application.query.filter_by(job_id=job_id).order_by(Application.applied_date.desc()).all()
    return render_template('view_applicants.html', job=job, applications=applications)

@app.route('/employer/application/<int:app_id>/update-status', methods=['POST'])
@login_required
def update_application_status(app_id):
    application = Application.query.get_or_404(app_id)
    job = application.job
    
    if current_user.role != 'employer' or job.employer_id != current_user.id:
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    application.status = request.form.get('status')
    db.session.commit()
    flash('Application status updated!', 'success')
    return redirect(url_for('view_applicants', job_id=job.id))

# Admin Dashboard
@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    if current_user.role != 'admin':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    users = User.query.all()
    jobs = Job.query.order_by(Job.posted_date.desc()).all()
    pending_jobs = Job.query.filter_by(is_approved=False).count()
    approved_jobs = Job.query.filter_by(is_approved=True).count()
    
    return render_template('admin_dashboard.html', users=users, jobs=jobs, 
                         pending_jobs=pending_jobs, approved_jobs=approved_jobs)

@app.route('/admin/approve-job/<int:job_id>', methods=['POST'])
@login_required
def approve_job(job_id):
    if current_user.role != 'admin':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    job = Job.query.get_or_404(job_id)
    job.is_approved = True
    db.session.commit()
    flash('Job approved successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete-job/<int:job_id>', methods=['POST'])
@login_required
def admin_delete_job(job_id):
    if current_user.role != 'admin':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    job = Job.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    flash('Job deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete-user/<int:user_id>', methods=['POST'])
@login_required
def delete_user(user_id):
    if current_user.role != 'admin':
        flash('Access denied!', 'danger')
        return redirect(url_for('index'))
    
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
        flash('Cannot delete admin user!', 'danger')
        return redirect(url_for('admin_dashboard'))
    
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Create default admin user if it doesn't exist
        admin = User.query.filter_by(email='admin@jobconnect.com').first()
        if not admin:
            admin = User(
                email='admin@jobconnect.com',
                password_hash=generate_password_hash('admin123'),
                name='Admin User',
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()
            print("Default admin created: admin@jobconnect.com / admin123")
    app.run(debug=True)

