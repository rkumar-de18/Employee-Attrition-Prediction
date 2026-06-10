
import os
import django
import random
import json
from datetime import timedelta
from django.utils import timezone

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attrition_project.settings')
django.setup()

from predictor.models import Employee, Prediction, HRAlert, HRTeamMember, AuditLog, WeeklyReport, BatchUpload

print("🚀 Seeding Live Demo Data...")

# 1. Ensure HR Team exists
HRTeamMember.objects.get_or_create(
    email='rkumarmadhyalla_csm236644@mgit.ac.in',
    defaults={
        'name': 'Rohan (Lead HR)',
        'role': 'HR Director',
        'is_active': True,
        'receive_critical_alerts': True,
        'receive_high_alerts': True,
        'receive_weekly_reports': True
    }
)

# 2. Create Departments and Roles
DEPTS = ['Research & Development', 'Sales', 'Human Resources', 'Hardware', 'Software']
ROLES = ['Manager', 'Developer', 'Sales Executive', 'HR Specialist', 'Research Scientist', 'Director']

# 3. Create Sample Employees and Predictions
def seed_employees(count=40):
    for i in range(count):
        emp_id = 1000 + i
        dept = random.choice(DEPTS)
        role = random.choice(ROLES)
        name = random.choice(['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda']) + f" {i}"
        
        emp, _ = Employee.objects.get_or_create(
            employee_number=emp_id,
            defaults={
                'name': name,
                'department': dept,
                'job_role': role,
                'age': random.randint(22, 60),
                'monthly_income': random.randint(3000, 15000),
                'years_at_company': random.randint(1, 20)
            }
        )
        
        # Create a prediction
        risk_score = random.randint(5, 95)
        risk_level = 'LOW'
        if risk_score >= 75: risk_level = 'CRITICAL'
        elif risk_score >= 50: risk_level = 'HIGH'
        elif risk_score >= 25: risk_level = 'MEDIUM'
        
        pred = Prediction.objects.create(
            employee=emp,
            attrition_probability=risk_score/100,
            attrition_risk=risk_score,
            stay_probability=100-risk_score,
            predicted_outcome=1 if risk_score >= 50 else 0,
            risk_level=risk_level,
            key_factors=['Frequent Overtime', 'Low Satisfaction'] if risk_score > 50 else ['Strong Tenure'],
            retention_actions=['⏰ Reduce overtime'] if risk_score > 50 else ['✅ Keep engaged'],
            feature_importances={}
        )
        
        # Create Alert for high risk
        if risk_level in ['HIGH', 'CRITICAL']:
            HRAlert.objects.create(
                prediction=pred,
                alert_type='CRITICAL_RISK' if risk_level == 'CRITICAL' else 'HIGH_RISK',
                status='NEW',
                email_sent=True,
                emails_sent_to=['rkumarmadhyalla_csm236644@mgit.ac.in']
            )

# 4. Create Audit Logs
def seed_audit():
    AuditLog.objects.create(
        log_type='BATCH_UPLOADED',
        description="Initial dataset seeding completed",
        details={'count': 40}
    )
    AuditLog.objects.create(
        log_type='REPORT_GENERATED',
        description="Weekly report for last week baseline created"
    )

# 5. Create a Weekly Report
def seed_report():
    week_start = timezone.now().date() - timedelta(days=7)
    WeeklyReport.objects.create(
        week_start=week_start,
        week_end=week_start + timedelta(days=6),
        total_predictions=150,
        critical_risk_count=12,
        high_risk_count=25,
        medium_risk_count=45,
        low_risk_count=68,
        top_departments_at_risk={'Sales': 15, 'R&D': 10},
        top_risk_factors={'Overtime': 30, 'Pay': 20},
        report_content={'summary': 'Simulated data for dashboard demo'}
    )

print("   - Seeding Employees & Predictions...")
seed_employees()
print("   - Seeding Audit Logs...")
seed_audit()
print("   - Seeding Weekly Report...")
seed_report()

print("✅ System Seeded with Live Data!")
