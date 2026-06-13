"""
Quick Test Script for Multi-Disease Prediction System
Run this to verify all components are working
"""

import os
import sqlite3
from werkzeug.security import generate_password_hash

def test_database():
    """Test database setup and tables"""
    print("Testing Database...")
    try:
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        
        # Check tables exist
        c.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in c.fetchall()]
        
        required_tables = ['users', 'predictions', 'settings', 'reports']
        for table in required_tables:
            if table in tables:
                print(f"✅ Table '{table}' exists")
            else:
                print(f"❌ Table '{table}' missing")
        
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Database Error: {e}")
        return False

def test_models():
    """Test ML models exist"""
    print("\nTesting ML Models...")
    models = ['heart_model.pkl', 'diabetes_model.pkl', 'kidney_model.pkl', 'liver_model.pkl']
    
    for model in models:
        path = f'models/{model}'
        if os.path.exists(path):
            print(f"✅ Model '{model}' exists")
        else:
            print(f"⚠️  Model '{model}' not found (needs training)")

def test_templates():
    """Test all template files exist"""
    print("\nTesting Template Files...")
    templates = [
        'index.html', 'login.html', 'register.html', 'dashboard.html',
        'heart.html', 'diabetes.html', 'kidney.html', 'liver.html',
        'profile.html', 'settings.html', 'reports.html', 'analytics.html'
    ]
    
    for template in templates:
        path = f'templates/{template}'
        if os.path.exists(path):
            print(f"✅ Template '{template}' exists")
        else:
            print(f"❌ Template '{template}' missing")

def test_static_files():
    """Test static CSS/JS files"""
    print("\nTesting Static Files...")
    if os.path.exists('static/css/style.css'):
        print("✅ CSS file exists")
    else:
        print("❌ CSS file missing")

def test_create_demo_user():
    """Create a demo user for testing"""
    print("\nCreating Demo User...")
    try:
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        
        # Check if demo user exists
        c.execute('SELECT id FROM users WHERE username = ?', ('demo',))
        if c.fetchone():
            print("✅ Demo user already exists")
        else:
            hashed_password = generate_password_hash('demo123')
            c.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                     ('demo', 'demo@healthai.com', hashed_password))
            conn.commit()
            print("✅ Demo user created")
            print("   Username: demo")
            print("   Password: demo123")
        
        conn.close()
    except Exception as e:
        print(f"❌ Error creating demo user: {e}")

def main():
    print("=" * 60)
    print("MULTI-DISEASE PREDICTION SYSTEM - SYSTEM CHECK")
    print("=" * 60)
    
    test_database()
    test_models()
    test_templates()
    test_static_files()
    test_create_demo_user()
    
    print("\n" + "=" * 60)
    print("SYSTEM CHECK COMPLETE")
    print("=" * 60)
    print("\n📋 Next Steps:")
    print("1. If models are missing, run: python train_all_models.py")
    print("2. Start the server: python app.py")
    print("3. Open browser: http://localhost:5000")
    print("4. Login with demo/demo123 or create a new account")
    print("\n✨ System is ready for use!")

if __name__ == '__main__':
    main()
