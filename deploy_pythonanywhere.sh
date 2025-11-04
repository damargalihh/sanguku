#!/bin/bash
# Quick Deploy Script untuk PythonAnywhere
# Jalankan di Bash Console PythonAnywhere

echo "🚀 Starting Sanguku Deployment..."

# 1. Setup Virtual Environment
echo "📦 Setting up virtual environment..."
cd /home/damargalihh/sanguku
python3.10 -m venv venv
source venv/bin/activate

# 2. Install Dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# 3. Collect Static Files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

# 4. Database Migration
echo "🗄️ Running migrations..."
python manage.py migrate

# 5. Create Superuser (Interactive)
echo "👤 Create superuser (skip if already exists)..."
python manage.py createsuperuser

echo "✅ Deployment complete!"
echo "📝 Don't forget to:"
echo "   1. Configure WSGI file"
echo "   2. Set virtualenv path in Web tab"
echo "   3. Configure static files mapping"
echo "   4. Reload web app"
echo ""
echo "🌐 Your app will be live at: https://damargalihh.pythonanywhere.com"
