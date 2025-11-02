# JobConnect - Job Board Web Application

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.0-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**A full-stack job posting and application platform built with Python Flask**

[Features](#-features) • [Tech Stack](#-technologies--programming-languages) • [Installation](#-installation--setup) • [Usage](#-usage) • [Project Structure](#-project-structure)

</div>

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Technologies & Programming Languages](#-technologies--programming-languages)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [API Endpoints](#-api-endpoints)
- [Database Schema](#-database-schema)
- [Security Features](#-security-features)
- [Deployment](#-deployment)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 About the Project

**JobConnect** is a comprehensive full-stack web application that serves as a job board platform connecting employers with job seekers. The platform facilitates the entire job application lifecycle - from job posting to application submission and management.

### Key Highlights

- **Three User Roles**: Candidates, Employers, and Administrators with role-based dashboards
- **Complete CRUD Operations**: Create, Read, Update, and Delete functionality for jobs and applications
- **File Upload System**: Secure resume upload and management
- **Advanced Search & Filtering**: Search jobs by keywords, category, and location
- **Admin Approval System**: Jobs require admin approval before going live
- **Application Tracking**: Status tracking for job applications (Pending, Under Review, Accepted, Rejected)

---

## ✨ Features

### 👤 For Job Seekers (Candidates)

- ✅ **User Registration & Authentication**: Secure email-based registration and login system
- ✅ **Job Browsing**: View all available job postings
- ✅ **Advanced Search**: Search jobs by title, company, description, or keywords
- ✅ **Smart Filtering**: Filter jobs by category (Full-time, Part-time, Contract, Remote, etc.) and location
- ✅ **Job Details**: View comprehensive job information including description, requirements, and skills needed
- ✅ **Application System**: Apply for jobs with cover letter and resume upload (PDF, DOC, DOCX)
- ✅ **Application Dashboard**: Track all submitted applications with status updates
- ✅ **Application History**: View application dates and current status for each job

### 🏢 For Employers

- ✅ **Company Registration**: Register as an employer/company
- ✅ **Job Posting**: Create detailed job postings with:
  - Job title and description
  - Company name and location
  - Category classification
  - Skills required
  - Salary information (optional)
- ✅ **Job Management**: Edit and delete job postings
- ✅ **Applicant Management**: View all applicants for each job posting
- ✅ **Application Status Updates**: Update application status (Pending, Under Review, Accepted, Rejected)
- ✅ **Resume Download**: Download and view candidate resumes
- ✅ **Dashboard Analytics**: View posted jobs and applicant counts

### ⚙️ For Administrators

- ✅ **User Management**: View all registered users (Candidates, Employers, Admins)
- ✅ **Job Approval System**: Approve or reject job postings before they go live
- ✅ **Content Moderation**: Delete inappropriate jobs or users
- ✅ **Site Statistics**: View total users, approved jobs, pending jobs
- ✅ **Complete Control**: Full administrative access to manage the platform

---

## 💻 Technologies & Programming Languages

### Backend
- **Python 3.7+** - Primary programming language
- **Flask 3.0.0** - Web framework
- **Flask-SQLAlchemy 3.1.1** - ORM (Object-Relational Mapping) for database operations
- **Flask-Login 0.6.3** - User session management and authentication
- **Werkzeug 3.0.1** - WSGI utilities, password hashing, and file handling
- **SQLAlchemy** - Database toolkit and ORM

### Frontend
- **HTML5** - Markup language for structure
- **CSS3** - Styling and custom design
- **JavaScript (ES6+)** - Client-side interactivity and form validation
- **Bootstrap 5.3.0** - CSS framework for responsive UI
- **Bootstrap Icons** - Icon library for UI elements

### Database
- **SQLite** - Lightweight relational database (default, for development)
- **PostgreSQL/MySQL** - Supported for production deployment (easily migratable)

### Development Tools
- **Git** - Version control
- **pip** - Package manager for Python dependencies

### Architecture Pattern
- **MVC (Model-View-Controller)** - Flask follows MVC pattern
- **RESTful Routing** - RESTful API design principles

---

## 🚀 Installation & Setup

### Prerequisites

- **Python 3.7 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** - Usually comes with Python
- **Git** - For cloning the repository (optional)

### Step-by-Step Installation

#### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/jobconnect.git
cd jobconnect
```

Or download and extract the ZIP file.

#### 2. Create Virtual Environment

```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Run the Application

```bash
python app.py
```

Or:

```bash
python3 app.py
```

#### 5. Access the Application

Open your web browser and navigate to:

```
http://localhost:5000
```

The application will automatically create the database and default admin user on first run.

### Default Admin Credentials

- **Email**: `admin@jobconnect.com`
- **Password**: `admin123`

⚠️ **Important**: Change the admin password immediately after first login!

---

## 📖 Usage

### Getting Started

1. **As an Admin:**
   - Login with default credentials
   - Approve pending job postings
   - Manage users and content

2. **As an Employer:**
   - Register a new account (select "Employer" role)
   - Post job openings
   - Wait for admin approval
   - View applicants and manage applications

3. **As a Candidate:**
   - Register a new account (select "Candidate" role)
   - Browse available jobs
   - Search and filter jobs
   - Apply for positions with resume

### Example Workflow

1. Employer posts a job → Job appears in "Pending" status
2. Admin approves the job → Job becomes visible to candidates
3. Candidate searches and finds the job
4. Candidate applies with resume → Application sent to employer
5. Employer reviews applications → Updates application status
6. Candidate views status updates in dashboard

---

## 📁 Project Structure

```
jobconnect/
│
├── app.py                    # Main Flask application file
│                             # Contains routes, models, and application logic
│
├── requirements.txt           # Python package dependencies
├── README.md                 # Project documentation
├── VSCODE_SETUP.md           # VSCode setup instructions
├── SETUP.md                  # Detailed setup guide
├── QUICK_START.txt           # Quick reference guide
├── .gitignore               # Git ignore rules
│
├── templates/               # Jinja2 HTML templates
│   ├── base.html            # Base template with navigation
│   ├── index.html           # Homepage
│   ├── login.html           # Login page
│   ├── register.html        # Registration page
│   ├── job_list.html        # Job listings page
│   ├── job_detail.html      # Job details page
│   ├── candidate_dashboard.html    # Candidate dashboard
│   ├── employer_dashboard.html     # Employer dashboard
│   ├── post_job.html        # Post new job form
│   ├── edit_job.html        # Edit job form
│   ├── view_applicants.html # View applicants page
│   └── admin_dashboard.html # Admin dashboard
│
├── static/                  # Static files
│   ├── css/
│   │   └── style.css       # Custom CSS styles
│   ├── js/
│   │   └── main.js         # JavaScript functions
│   └── uploads/            # Resume uploads directory
│       └── .gitkeep        # Keep directory in git
│
└── jobconnect.db           # SQLite database (auto-generated)
```

---

## 📸 Screenshots

> **Note**: Add screenshots of your application here to showcase the UI

```
[Screenshots Placeholder]
- Homepage
- Job Listings
- Candidate Dashboard
- Employer Dashboard
- Admin Panel
- Application Form
```

---

## 🔌 API Endpoints

### Authentication Routes
- `GET/POST /register` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout

### Job Routes
- `GET /` - Homepage with featured jobs
- `GET /jobs` - Browse all jobs (with search/filter)
- `GET /jobs/<job_id>` - View job details
- `POST /jobs/<job_id>/apply` - Apply for a job

### Candidate Routes
- `GET /candidate/dashboard` - Candidate dashboard

### Employer Routes
- `GET /employer/dashboard` - Employer dashboard
- `GET/POST /employer/post-job` - Create new job
- `GET/POST /employer/edit-job/<job_id>` - Edit job
- `POST /employer/delete-job/<job_id>` - Delete job
- `GET /employer/job/<job_id>/applicants` - View applicants
- `POST /employer/application/<app_id>/update-status` - Update status

### Admin Routes
- `GET /admin/dashboard` - Admin dashboard
- `POST /admin/approve-job/<job_id>` - Approve job
- `POST /admin/delete-job/<job_id>` - Delete job
- `POST /admin/delete-user/<user_id>` - Delete user

### File Routes
- `GET /uploads/<filename>` - Download uploaded resume

---

## 🗄️ Database Schema

### User Model
- `id` (Integer, Primary Key)
- `email` (String, Unique)
- `password_hash` (String)
- `name` (String)
- `role` (String: 'candidate', 'employer', 'admin')
- `created_at` (DateTime)

### Job Model
- `id` (Integer, Primary Key)
- `title` (String)
- `description` (Text)
- `company` (String)
- `location` (String)
- `category` (String)
- `skills_required` (Text)
- `salary` (String, Optional)
- `posted_date` (DateTime)
- `employer_id` (ForeignKey → User)
- `is_approved` (Boolean)

### Application Model
- `id` (Integer, Primary Key)
- `candidate_id` (ForeignKey → User)
- `job_id` (ForeignKey → Job)
- `cover_letter` (Text, Optional)
- `resume_filename` (String, Optional)
- `applied_date` (DateTime)
- `status` (String: 'pending', 'reviewed', 'accepted', 'rejected')
- Unique constraint on (candidate_id, job_id)

---

## 🔒 Security Features

- ✅ **Password Hashing**: Uses Werkzeug's secure password hashing (PBKDF2)
- ✅ **Session Management**: Flask-Login handles secure user sessions
- ✅ **Role-Based Access Control**: Different permissions for different user roles
- ✅ **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection attacks
- ✅ **File Upload Validation**: Validates file types (PDF, DOC, DOCX) and size limits (16MB)
- ✅ **Secure Filename Handling**: Uses `secure_filename` to prevent directory traversal
- ✅ **CSRF Protection**: Ready for Flask-WTF CSRF tokens (can be added)
- ✅ **Input Validation**: Form validation on both client and server side

---

## 🚢 Deployment

### Deployment Options

#### Render
1. Connect your GitHub repository
2. Select Python as environment
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python app.py`
5. Add PostgreSQL database (optional, for production)

#### Railway
1. Connect GitHub repository
2. Railway auto-detects Python
3. Add PostgreSQL database
4. Update DATABASE_URL in environment variables

#### Heroku
1. Install Heroku CLI
2. Create `Procfile`: `web: python app.py`
3. Deploy: `git push heroku main`
4. Add PostgreSQL addon

### Production Checklist

Before deploying to production:

- [ ] Change `SECRET_KEY` in `app.py` to a secure random string
- [ ] Switch from SQLite to PostgreSQL or MySQL
- [ ] Set up environment variables for sensitive data
- [ ] Configure proper file upload storage (S3, Cloudinary, etc.)
- [ ] Set up HTTPS/SSL certificate
- [ ] Configure CORS if needed
- [ ] Set up logging and error tracking
- [ ] Configure database backups
- [ ] Set up email service for notifications (optional)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 Python style guide
- Write clear commit messages
- Add comments for complex logic
- Update documentation as needed
- Test your changes before submitting

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- Flask community for excellent documentation
- Bootstrap team for the UI framework
- All contributors and users of this project

---

## 📊 Project Status

✅ **Active Development** - Project is fully functional and ready for use

**Current Version**: 1.0.0

**Last Updated**: 2024

---

## 🎓 Learning Outcomes

This project demonstrates:

- Full-stack web development skills
- RESTful API design and implementation
- Database design and ORM usage
- User authentication and authorization
- File upload handling
- Role-based access control
- Frontend-backend integration
- Responsive web design
- Deployment practices

---

<div align="center">

**⭐ If you found this project helpful, please give it a star! ⭐**

Made with ❤️ using Python & Flask

</div>
