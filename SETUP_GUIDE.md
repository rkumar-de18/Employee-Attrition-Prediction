# Employee Attrition Prediction System - Enhanced Edition

A production-ready Django application for predicting employee attrition with database storage, automated email alerts, and weekly reports.

## 🆕 New Features (PostgreSQL + Email Alerts Edition)

✅ **PostgreSQL Database** — Replace JSON files with persistent storage
✅ **Automated Email Alerts** — Send real-time alerts to HR team for high-risk employees
✅ **Weekly Reports** — Automated attrition analysis reports sent to HR
✅ **Celery Task Queue** — Async background jobs (emails, reports)
✅ **Admin Dashboard** — Manage alerts, view predictions, track HR actions
✅ **Audit Logging** — Full compliance trail of all system activities
✅ **Docker Support** — Easy deployment with Docker Compose

---

## 🚀 Quick Start (Option 1: Docker - Recommended)

### Prerequisites
- Docker
- Docker Compose

### Setup

```bash
# Clone/navigate to project
cd attrition_django

# Copy environment file
cp .env.example .env

# Edit .env with your email credentials
# Lines to update:
#   EMAIL_HOST_USER=your-email@gmail.com
#   EMAIL_HOST_PASSWORD=your-gmail-app-password

# Start all services (PostgreSQL, Redis, Django, Celery, Beat)
docker-compose up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Load HR team members
docker-compose exec web python manage.py load_hr_team

# Create superuser for admin panel
docker-compose exec web python manage.py createsuperuser

# Access the app
# Web: http://localhost:8000
# Admin: http://localhost:8000/admin
```

---

## 🛠 Quick Start (Option 2: Local Setup)

### Prerequisites
- Python 3.11+
- PostgreSQL 13+
- Redis 6+

### Installation

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Copy environment file
cp .env.example .env

# 3. Configure PostgreSQL (update .env)
DB_HOST=localhost
DB_NAME=attrition_db
DB_USER=postgres
DB_PASSWORD=postgres

# 4. Configure Email (Gmail example)
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password  # Not your password! App-specific password

# 5. Run migrations
python manage.py migrate

# 6. Load HR team members
python manage.py load_hr_team

# 7. Create superuser
python manage.py createsuperuser

# 8. Start Django development server
python manage.py runserver

# 9. In another terminal, start Celery worker
celery -A attrition_project worker -l info

# 10. In another terminal, start Celery Beat (scheduler)
celery -A attrition_project beat -l info --scheduler django_celery_beat.schedulers:DatabaseScheduler

# Access the app
# Web: http://127.0.0.1:8000
# Admin: http://127.0.0.1:8000/admin
```

---

## 📧 Email Configuration

### Gmail Setup (Recommended for Testing)

1. **Enable 2-Factor Authentication** on your Gmail account
2. **Generate App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Windows Computer"
   - Copy the generated 16-character password
3. **Update .env**:
   ```
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=xxxx xxxx xxxx xxxx
   DEFAULT_FROM_EMAIL=your-email@gmail.com
   ```

### Other Email Providers
- **Office 365**: SMTP: smtp.office365.com, Port: 587
- **SendGrid**: SMTP: smtp.sendgrid.net, Port: 587
- **Mailgun**: SMTP: smtp.mailgun.org, Port: 587

---

## 📋 Database Models

### New Tables
- **Employee** — Master employee records
- **Prediction** — All predictions with risk scores
- **HRAlert** — High-risk employee alerts for HR action
- **BatchUpload** — Track CSV batch uploads
- **WeeklyReport** — Generated weekly analysis reports
- **AuditLog** — Compliance audit trail
- **HRTeamMember** — HR team contact list for alerts

---

## 🔔 Alert System

### How It Works

1. **Individual Prediction** (`/predict` endpoint)
   - If risk ≥ 50% → HRAlert created
   - → Celery sends email to HR team immediately
   
2. **Batch Upload** (`/upload_csv` endpoint)
   - All high-risk employees alert at once
   - HR team receives emails asynchronously
   - Batch status tracked

3. **Weekly Report** (Every Monday 6 AM)
   - Generates aggregate statistics
   - Sends to all HR managers
   - Includes top risk factors

### Customizing Alert Recipients

In Django Admin:
1. Go to http://localhost:8000/admin
2. Navigate to "HR Team Members"
3. Add/edit team members
4. Set alert preferences per person

---

## 📊 API Endpoints

### Single Prediction
```bash
POST /predict
Content-Type: application/json

{
  "EmployeeNumber": 1,
  "Age": 32,
  "Department": "Sales",
  "JobRole": "Sales Executive",
  "MonthlyIncome": 5000,
  "JobSatisfaction": 3,
  "WorkLifeBalance": 2,
  ...
}

Response:
{
  "prediction": 1,
  "attrition_risk": 68.5,
  "risk_level": "HIGH",
  "alert_sent": true,  ← Alert email sent!
  "key_factors": ["Low Job Satisfaction", "Poor Work-Life Balance"],
  "retention_actions": ["😊 Schedule 1:1 feedback session", ...]
}
```

### Batch Upload
```bash
POST /upload_csv
Content-Type: multipart/form-data

file: employees.csv
user: john@company.com

Response:
{
  "results": [...],
  "total": 150,
  "batch_id": 3,
  "high_risk_count": 12  ← 12 alerts sent!
}
```

### Get Employees
```bash
GET /api/employees

Response:
[
  {"id": "1", "name": "John Doe", "dept": "Sales", "role": "Manager"},
  ...
]
```

---

## 🔧 Management Commands

```bash
# Load initial HR team
python manage.py load_hr_team

# Generate weekly report manually
python manage.py generate_weekly_report

# View scheduled tasks
python manage.py show_migrations
```

---

## 📈 Monitoring & Troubleshooting

### Check Celery Tasks
```bash
# View pending tasks
celery -A attrition_project inspect active

# View completed tasks
celery -A attrition_project inspect registered

# View worker stats
celery -A attrition_project inspect stats
```

### View Logs
```bash
# Django logs
tail -f logs/django.log

# Celery worker logs (running in terminal)
# Celery Beat logs (running in terminal)
```

### Common Issues

**Issue: Emails not sending**
- Check EMAIL settings in .env
- Verify SMTP credentials
- Check `django.log` for SMTP errors
- Try sending test email: `python manage.py shell`

**Issue: Celery tasks not running**
- Verify Redis is running: `redis-cli ping`
- Check Celery worker is running
- View task queue: `celery -A attrition_project inspect active`

**Issue: Database connection failed**
- Verify PostgreSQL is running
- Check DB credentials in .env
- Run `python manage.py migrate` to ensure schema is created

---

## 🎓 Learning Resources

### Django + Celery Architecture
- Celery tasks run asynchronously in background
- Redis acts as message broker
- Django Celery Beat schedules periodic tasks

### Database Design
- Predictions stored with employee data
- Audit logs track every action
- Alert table links predictions to HR actions

### Email Templates
- HTML templates in `predictor/templates/predictor/email/`
- Plain text fallbacks for compatibility
- Customize look & feel

---

## 📝 Next Steps (Advanced Features)

1. **Improve Model Accuracy**: Replace Random Forest with XGBoost/LightGBM
2. **Real-Time Dashboard**: Add Grafana for ML monitoring
3. **Feedback Loop**: Store actual attrition outcomes and retrain
4. **REST API Documentation**: Add Swagger/OpenAPI
5. **Authentication**: JWT tokens for API access
6. **Deployment**: Deploy to AWS/Azure with CloudFormation/Terraform

---

## 📞 Support

For issues or questions:
1. Check logs: `logs/django.log`
2. Review Django documentation: https://docs.djangoproject.com
3. Check Celery docs: https://docs.celeryproject.io

---

## 📄 License

This project is for educational purposes. Modify as needed for your organization.
