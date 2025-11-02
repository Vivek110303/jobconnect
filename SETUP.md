# Quick Setup Guide

## Prerequisites
- Python 3.7 or higher installed
- pip (Python package manager)

## Installation Steps

### 1. Navigate to Project Directory
```bash
cd "/Users/madhakvivek/Documents/Python Project"
```

### 2. Create Virtual Environment (Recommended)
```bash
# On macOS/Linux:
python3 -m venv venv
source venv/bin/activate

# On Windows:
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

## Default Admin Credentials

- **Email**: admin@jobconnect.com
- **Password**: admin123

⚠️ **Important**: Change the admin password after first login!

## Testing the Application

### 1. Register as Candidate
- Click "Register"
- Fill in your details
- Select "Job Seeker / Candidate"
- Login with your credentials

### 2. Register as Employer
- Click "Register"
- Fill in your details
- Select "Employer / Company"
- Login with your credentials

### 3. Post a Job (Employer)
- Login as employer
- Click "Post New Job" from dashboard
- Fill in job details
- Submit (will require admin approval)

### 4. Approve Jobs (Admin)
- Login as admin (use default credentials)
- View pending jobs in admin dashboard
- Click "Approve" to make jobs visible

### 5. Apply for Jobs (Candidate)
- Login as candidate
- Browse jobs
- Click on a job to view details
- Submit application with cover letter and resume

## Project Structure

```
Python Project/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── SETUP.md                  # This file
├── .gitignore               # Git ignore file
├── templates/               # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── job_list.html
│   ├── job_detail.html
│   ├── candidate_dashboard.html
│   ├── employer_dashboard.html
│   ├── post_job.html
│   ├── edit_job.html
│   ├── view_applicants.html
│   └── admin_dashboard.html
└── static/                  # Static files
    ├── css/
    │   └── style.css
    ├── js/
    │   └── main.js
    └── uploads/             # Resume uploads folder
```

## Troubleshooting

### Import Errors
If you see import errors, make sure:
1. Virtual environment is activated
2. All dependencies are installed: `pip install -r requirements.txt`

### Database Issues
The database (jobconnect.db) will be created automatically on first run.
If you need to reset the database, delete `jobconnect.db` and restart the app.

### Port Already in Use
If port 5000 is in use, edit `app.py` and change:
```python
app.run(debug=True, port=5001)  # or any other available port
```

## Next Steps

1. Change the SECRET_KEY in `app.py` for production
2. Consider switching to PostgreSQL/MySQL for production
3. Add email notifications (Flask-Mail)
4. Implement job recommendations
5. Add API endpoints

## Support

For issues or questions, refer to the README.md file.

