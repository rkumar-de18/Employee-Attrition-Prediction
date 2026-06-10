#!/bin/bash

# Quick setup script for local development
# Usage: bash setup.sh

set -e

echo "🚀 Employee Attrition Prediction System - Setup Script"
echo "======================================================"

# Check Python version
echo "✓ Checking Python version..."
python3 --version

# Create .env file
if [ ! -f .env ]; then
    echo "✓ Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your email credentials"
else
    echo "✓ .env file already exists"
fi

# Install dependencies
echo "✓ Installing Python dependencies..."
pip install -r requirements.txt -q

# Run migrations
echo "✓ Running database migrations..."
python manage.py migrate

# Load HR team
echo "✓ Loading HR team members..."
python manage.py load_hr_team

# Create superuser prompt
echo ""
echo "📝 Create Django superuser (for admin panel)"
python manage.py createsuperuser

# Collect static files
echo "✓ Collecting static files..."
python manage.py collectstatic --noinput -q

# Summary
echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Start Django: python manage.py runserver"
echo "2. Start Celery worker: celery -A attrition_project worker -l info"
echo "3. Start Celery Beat: celery -A attrition_project beat -l info"
echo ""
echo "Web app: http://127.0.0.1:8000"
echo "Admin:   http://127.0.0.1:8000/admin"
echo ""
