"""
AI-Powered Multi-Disease Risk Prediction System
Main Flask Application
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import joblib
import numpy as np
import pandas as pd
from datetime import datetime
import os
from functools import wraps
import io
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Database initialization
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        phone TEXT,
        profile_image TEXT,
        last_login TIMESTAMP,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Predictions table
    c.execute('''CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        disease_type TEXT NOT NULL,
        input_data TEXT NOT NULL,
        prediction_result TEXT NOT NULL,
        risk_percentage REAL NOT NULL,
        risk_category TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )''')
    
    # Settings table
    c.execute('''CREATE TABLE IF NOT EXISTS settings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE NOT NULL,
        theme TEXT DEFAULT 'dark',
        email_notifications INTEGER DEFAULT 1,
        prediction_alerts INTEGER DEFAULT 1,
        report_notifications INTEGER DEFAULT 1,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )''')
    
    # Reports table
    c.execute('''CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        prediction_id INTEGER NOT NULL,
        report_data TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users (id),
        FOREIGN KEY (prediction_id) REFERENCES predictions (id)
    )''')
    
    conn.commit()
    conn.close()

init_db()

# Load ML models
models = {}
try:
    models['heart'] = joblib.load('models/heart_model.pkl')
    models['diabetes'] = joblib.load('models/diabetes_model.pkl')
    models['kidney'] = joblib.load('models/kidney_model.pkl')
    models['liver'] = joblib.load('models/liver_model.pkl')
except:
    print("Models not found. Please train models first.")

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if not username or not email or not password:
            return jsonify({'success': False, 'message': 'All fields are required'})
        
        hashed_password = generate_password_hash(password)
        
        try:
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            c.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                     (username, email, hashed_password))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Registration successful'})
        except sqlite3.IntegrityError:
            return jsonify({'success': False, 'message': 'Username or email already exists'})
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = c.fetchone()
        
        if user and check_password_hash(user[3], password):
            # Update last login
            c.execute('UPDATE users SET last_login = ? WHERE id = ?', (datetime.now(), user[0]))
            conn.commit()
            
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['email'] = user[2]
            conn.close()
            return jsonify({'success': True, 'message': 'Login successful'})
        else:
            conn.close()
            return jsonify({'success': False, 'message': 'Invalid credentials'})
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM predictions WHERE user_id = ? ORDER BY created_at DESC LIMIT 10',
             (session['user_id'],))
    predictions = c.fetchall()
    conn.close()
    return render_template('dashboard.html', username=session['username'], predictions=predictions)

@app.route('/heart')
@login_required
def heart():
    return render_template('heart.html')

@app.route('/diabetes')
@login_required
def diabetes():
    return render_template('diabetes.html')

@app.route('/kidney')
@login_required
def kidney():
    return render_template('kidney.html')

@app.route('/liver')
@login_required
def liver():
    return render_template('liver.html')

# Prediction API endpoints
@app.route('/predict/heart', methods=['POST'])
@login_required
def predict_heart():
    try:
        data = request.get_json()
        features = np.array([[
            data['age'], data['sex'], data['cp'], data['trestbps'],
            data['chol'], data['fbs'], data['restecg'], data['thalach'],
            data['exang'], data['oldpeak']
        ]])
        
        prediction = models['heart'].predict(features)[0]
        probability = models['heart'].predict_proba(features)[0][1] * 100
        
        risk_category = 'Low Risk' if probability < 30 else 'Medium Risk' if probability < 70 else 'High Risk'
        
        # Save to database
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('''INSERT INTO predictions 
                    (user_id, disease_type, input_data, prediction_result, risk_percentage, risk_category)
                    VALUES (?, ?, ?, ?, ?, ?)''',
                 (session['user_id'], 'Heart Disease', str(data), str(prediction), probability, risk_category))
        conn.commit()
        conn.close()
        
        recommendations = get_recommendations('heart', risk_category)
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'probability': round(probability, 2),
            'risk_category': risk_category,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/predict/diabetes', methods=['POST'])
@login_required
def predict_diabetes():
    try:
        data = request.get_json()
        features = np.array([[
            data['pregnancies'], data['glucose'], data['bloodPressure'],
            data['skinThickness'], data['insulin'], data['bmi'],
            data['diabetesPedigree'], data['age']
        ]])
        
        prediction = models['diabetes'].predict(features)[0]
        probability = models['diabetes'].predict_proba(features)[0][1] * 100
        
        risk_category = 'Low Risk' if probability < 30 else 'Medium Risk' if probability < 70 else 'High Risk'
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('''INSERT INTO predictions 
                    (user_id, disease_type, input_data, prediction_result, risk_percentage, risk_category)
                    VALUES (?, ?, ?, ?, ?, ?)''',
                 (session['user_id'], 'Diabetes', str(data), str(prediction), probability, risk_category))
        conn.commit()
        conn.close()
        
        recommendations = get_recommendations('diabetes', risk_category)
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'probability': round(probability, 2),
            'risk_category': risk_category,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/predict/kidney', methods=['POST'])
@login_required
def predict_kidney():
    try:
        data = request.get_json()
        features = np.array([[
            data['bp'], data['sg'], data['al'], data['su'],
            data['bgr'], data['bu'], data['sc'], data['sod'],
            data['pot'], data['hemo']
        ]])
        
        prediction = models['kidney'].predict(features)[0]
        probability = models['kidney'].predict_proba(features)[0][1] * 100
        
        risk_category = 'Low Risk' if probability < 30 else 'Medium Risk' if probability < 70 else 'High Risk'
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('''INSERT INTO predictions 
                    (user_id, disease_type, input_data, prediction_result, risk_percentage, risk_category)
                    VALUES (?, ?, ?, ?, ?, ?)''',
                 (session['user_id'], 'Kidney Disease', str(data), str(prediction), probability, risk_category))
        conn.commit()
        conn.close()
        
        recommendations = get_recommendations('kidney', risk_category)
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'probability': round(probability, 2),
            'risk_category': risk_category,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/predict/liver', methods=['POST'])
@login_required
def predict_liver():
    try:
        data = request.get_json()
        features = np.array([[
            data['age'], data['gender'], data['totalBilirubin'],
            data['directBilirubin'], data['alkalinePhosphotase'],
            data['alamineAminotransferase'], data['aspartateAminotransferase'],
            data['totalProteins'], data['albumin']
        ]])
        
        prediction = models['liver'].predict(features)[0]
        probability = models['liver'].predict_proba(features)[0][1] * 100
        
        risk_category = 'Low Risk' if probability < 30 else 'Medium Risk' if probability < 70 else 'High Risk'
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('''INSERT INTO predictions 
                    (user_id, disease_type, input_data, prediction_result, risk_percentage, risk_category)
                    VALUES (?, ?, ?, ?, ?, ?)''',
                 (session['user_id'], 'Liver Disease', str(data), str(prediction), probability, risk_category))
        conn.commit()
        conn.close()
        
        recommendations = get_recommendations('liver', risk_category)
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'probability': round(probability, 2),
            'risk_category': risk_category,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/history')
@login_required
def history():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM predictions WHERE user_id = ? ORDER BY created_at DESC',
             (session['user_id'],))
    predictions = c.fetchall()
    conn.close()
    
    history_data = []
    for pred in predictions:
        history_data.append({
            'id': pred[0],
            'disease_type': pred[2],
            'risk_percentage': pred[5],
            'risk_category': pred[6],
            'created_at': pred[7]
        })
    
    return jsonify({'success': True, 'data': history_data})

@app.route('/analytics')
@login_required
def analytics():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT disease_type, COUNT(*) FROM predictions WHERE user_id = ? GROUP BY disease_type',
             (session['user_id'],))
    disease_counts = c.fetchall()
    
    c.execute('SELECT risk_category, COUNT(*) FROM predictions WHERE user_id = ? GROUP BY risk_category',
             (session['user_id'],))
    risk_counts = c.fetchall()
    conn.close()
    
    return jsonify({
        'success': True,
        'disease_distribution': dict(disease_counts),
        'risk_distribution': dict(risk_counts)
    })

def get_recommendations(disease, risk_category):
    recommendations = {
        'heart': {
            'Low Risk': ['Maintain regular exercise', 'Eat heart-healthy diet', 'Monitor blood pressure'],
            'Medium Risk': ['Consult cardiologist', 'Reduce salt intake', 'Manage stress', 'Regular checkups'],
            'High Risk': ['Immediate medical consultation', 'Medication review', 'Lifestyle changes', 'Emergency plan']
        },
        'diabetes': {
            'Low Risk': ['Balanced diet', 'Regular exercise', 'Monitor blood sugar'],
            'Medium Risk': ['Consult endocrinologist', 'Reduce sugar intake', 'Weight management', 'Regular testing'],
            'High Risk': ['Immediate medical attention', 'Insulin therapy review', 'Strict diet control', 'Daily monitoring']
        },
        'kidney': {
            'Low Risk': ['Stay hydrated', 'Healthy diet', 'Regular checkups'],
            'Medium Risk': ['Consult nephrologist', 'Monitor kidney function', 'Control blood pressure', 'Reduce protein'],
            'High Risk': ['Urgent medical care', 'Dialysis assessment', 'Strict fluid control', 'Medication adjustment']
        },
        'liver': {
            'Low Risk': ['Avoid alcohol', 'Healthy diet', 'Regular exercise'],
            'Medium Risk': ['Consult hepatologist', 'Liver function tests', 'Avoid toxins', 'Weight management'],
            'High Risk': ['Emergency consultation', 'Treatment plan', 'Strict diet', 'Avoid all alcohol']
        }
    }
    return recommendations.get(disease, {}).get(risk_category, [])

# Profile Page
@app.route('/profile')
@login_required
def profile():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
    user = c.fetchone()
    c.execute('SELECT COUNT(*) FROM predictions WHERE user_id = ?', (session['user_id'],))
    prediction_count = c.fetchone()[0]
    conn.close()
    
    return render_template('profile.html', user=user, prediction_count=prediction_count)

@app.route('/profile/update', methods=['POST'])
@login_required
def update_profile():
    try:
        data = request.get_json()
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        
        if 'username' in data:
            c.execute('UPDATE users SET username = ? WHERE id = ?', (data['username'], session['user_id']))
            session['username'] = data['username']
        if 'email' in data:
            c.execute('UPDATE users SET email = ? WHERE id = ?', (data['email'], session['user_id']))
            session['email'] = data['email']
        if 'phone' in data:
            c.execute('UPDATE users SET phone = ? WHERE id = ?', (data['phone'], session['user_id']))
        
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Profile updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

# Settings Page
@app.route('/settings')
@login_required
def settings():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
    user = c.fetchone()
    c.execute('SELECT * FROM settings WHERE user_id = ?', (session['user_id'],))
    user_settings = c.fetchone()
    
    # Create default settings if not exists
    if not user_settings:
        c.execute('INSERT INTO settings (user_id) VALUES (?)', (session['user_id'],))
        conn.commit()
        c.execute('SELECT * FROM settings WHERE user_id = ?', (session['user_id'],))
        user_settings = c.fetchone()
    
    conn.close()
    return render_template('settings.html', user=user, settings=user_settings)

@app.route('/settings/update', methods=['POST'])
@login_required
def update_settings():
    try:
        data = request.get_json()
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        
        if 'theme' in data:
            c.execute('UPDATE settings SET theme = ? WHERE user_id = ?', (data['theme'], session['user_id']))
        if 'email_notifications' in data:
            c.execute('UPDATE settings SET email_notifications = ? WHERE user_id = ?', (data['email_notifications'], session['user_id']))
        if 'prediction_alerts' in data:
            c.execute('UPDATE settings SET prediction_alerts = ? WHERE user_id = ?', (data['prediction_alerts'], session['user_id']))
        if 'report_notifications' in data:
            c.execute('UPDATE settings SET report_notifications = ? WHERE user_id = ?', (data['report_notifications'], session['user_id']))
        
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Settings updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/settings/change-password', methods=['POST'])
@login_required
def change_password():
    try:
        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('SELECT password FROM users WHERE id = ?', (session['user_id'],))
        user = c.fetchone()
        
        if not check_password_hash(user[0], current_password):
            conn.close()
            return jsonify({'success': False, 'message': 'Current password is incorrect'})
        
        hashed_password = generate_password_hash(new_password)
        c.execute('UPDATE users SET password = ? WHERE id = ?', (hashed_password, session['user_id']))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Password changed successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

# Reports Page
@app.route('/reports')
@login_required
def reports():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''SELECT p.*, r.id as report_id, r.created_at as report_date 
                 FROM predictions p 
                 LEFT JOIN reports r ON p.id = r.prediction_id 
                 WHERE p.user_id = ? 
                 ORDER BY p.created_at DESC''', (session['user_id'],))
    predictions = c.fetchall()
    conn.close()
    return render_template('reports.html', predictions=predictions)

@app.route('/reports/generate/<int:prediction_id>')
@login_required
def generate_report(prediction_id):
    try:
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('SELECT * FROM predictions WHERE id = ? AND user_id = ?', (prediction_id, session['user_id']))
        prediction = c.fetchone()
        
        if not prediction:
            return jsonify({'success': False, 'message': 'Prediction not found'})
        
        # Check if report already exists
        c.execute('SELECT id FROM reports WHERE prediction_id = ? AND user_id = ?', (prediction_id, session['user_id']))
        existing_report = c.fetchone()
        
        if not existing_report:
            # Create report
            report_data = {
                'disease': prediction[2],
                'risk_category': prediction[6],
                'risk_percentage': prediction[5],
                'date': prediction[7]
            }
            c.execute('INSERT INTO reports (user_id, prediction_id, report_data) VALUES (?, ?, ?)',
                     (session['user_id'], prediction_id, str(report_data)))
            conn.commit()
        
        conn.close()
        return jsonify({'success': True, 'message': 'Report generated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/reports/download/<int:prediction_id>')
@login_required
def download_report(prediction_id):
    try:
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('SELECT * FROM predictions WHERE id = ? AND user_id = ?', (prediction_id, session['user_id']))
        prediction = c.fetchone()
        c.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
        user = c.fetchone()
        conn.close()
        
        if not prediction:
            return "Prediction not found", 404
        
        # Generate PDF
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Title
        title_style = ParagraphStyle(name='CustomTitle', parent=styles['Heading1'], fontSize=24, textColor=colors.HexColor('#00b4d8'))
        title = Paragraph('<b>HealthAI Medical Report</b>', title_style)
        elements.append(title)
        elements.append(Spacer(1, 20))
        
        # Patient Info
        data = [
            ['Patient Name:', user[1]],
            ['Email:', user[2]],
            ['Disease Type:', prediction[2]],
            ['Risk Category:', prediction[6]],
            ['Risk Percentage:', f"{prediction[5]}%"],
            ['Date:', prediction[7]]
        ]
        
        table = Table(data, colWidths=[2*inch, 4*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(table)
        elements.append(Spacer(1, 20))
        
        # Recommendations
        rec_title = Paragraph('<b>Recommendations:</b>', styles['Heading2'])
        elements.append(rec_title)
        elements.append(Spacer(1, 10))
        
        disease_key = prediction[2].split()[0].lower()
        recs = get_recommendations(disease_key, prediction[6])
        for rec in recs:
            rec_text = Paragraph(f'• {rec}', styles['Normal'])
            elements.append(rec_text)
            elements.append(Spacer(1, 5))
        
        doc.build(elements)
        buffer.seek(0)
        
        return send_file(buffer, as_attachment=True, download_name=f'report_{prediction_id}.pdf', mimetype='application/pdf')
    except Exception as e:
        return f"Error generating report: {str(e)}", 500

@app.route('/reports/delete/<int:prediction_id>', methods=['POST'])
@login_required
def delete_report(prediction_id):
    try:
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('DELETE FROM reports WHERE prediction_id = ? AND user_id = ?', (prediction_id, session['user_id']))
        c.execute('DELETE FROM predictions WHERE id = ? AND user_id = ?', (prediction_id, session['user_id']))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Report deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

# Analytics Page
@app.route('/analytics-page')
@login_required
def analytics_page():
    return render_template('analytics.html')

if __name__ == '__main__':
    app.run(debug=True)
