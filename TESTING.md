# Testing Guide

Comprehensive testing guide for the AI-Powered Multi-Disease Prediction System.

## Table of Contents
1. [Manual Testing](#manual-testing)
2. [API Testing](#api-testing)
3. [Model Testing](#model-testing)
4. [UI Testing](#ui-testing)
5. [Security Testing](#security-testing)

## Manual Testing

### Authentication Testing

#### Test Case 1: User Registration
**Steps:**
1. Navigate to `/register`
2. Enter username: `testuser`
3. Enter email: `test@example.com`
4. Enter password: `Test123!`
5. Click "Register"

**Expected Result:**
- Success message displayed
- Redirected to login page
- User added to database

**Edge Cases:**
- Duplicate username → Error message
- Invalid email format → Validation error
- Weak password → Should still work (no validation yet)

#### Test Case 2: User Login
**Steps:**
1. Navigate to `/login`
2. Enter valid username
3. Enter valid password
4. Click "Login"

**Expected Result:**
- Success message
- Redirected to dashboard
- Session created

**Edge Cases:**
- Invalid username → Error message
- Wrong password → Error message
- Empty fields → Validation error

#### Test Case 3: Logout
**Steps:**
1. Login to application
2. Click "Logout"

**Expected Result:**
- Session cleared
- Redirected to homepage
- Cannot access protected routes

### Prediction Testing

#### Test Case 4: Heart Disease Prediction
**Sample Input:**
```
Age: 55
Sex: Male (1)
Chest Pain Type: 2
Resting Blood Pressure: 130
Cholesterol: 250
Fasting Blood Sugar: Yes (1)
Resting ECG: 0
Maximum Heart Rate: 150
Exercise Angina: No (0)
ST Depression: 1.5
```

**Expected Result:**
- Prediction result displayed
- Risk percentage shown
- Risk category determined
- Recommendations provided
- Saved to database

**Edge Cases:**
- Negative age → Should handle gracefully
- Out of range values → Model should still predict
- Missing fields → Validation error

#### Test Case 5: Diabetes Prediction
**Sample Input:**
```
Pregnancies: 2
Glucose: 140
Blood Pressure: 80
Skin Thickness: 25
Insulin: 100
BMI: 28.5
Diabetes Pedigree: 0.5
Age: 45
```

**Expected Result:**
- Same as Test Case 4

#### Test Case 6: Kidney Disease Prediction
**Sample Input:**
```
Blood Pressure: 80
Specific Gravity: 1.020
Albumin: 1
Sugar: 0
Blood Glucose Random: 120
Blood Urea: 40
Serum Creatinine: 1.2
Sodium: 140
Potassium: 4.5
Hemoglobin: 12.5
```

**Expected Result:**
- Same as Test Case 4

#### Test Case 7: Liver Disease Prediction
**Sample Input:**
```
Age: 50
Gender: Male (1)
Total Bilirubin: 1.2
Direct Bilirubin: 0.4
Alkaline Phosphotase: 200
Alamine Aminotransferase: 40
Aspartate Aminotransferase: 35
Total Proteins: 7.0
Albumin: 4.0
```

**Expected Result:**
- Same as Test Case 4

### Dashboard Testing

#### Test Case 8: View Dashboard
**Steps:**
1. Login to application
2. Navigate to `/dashboard`

**Expected Result:**
- Welcome message with username
- 4 disease prediction cards displayed
- Recent predictions table visible
- Analytics chart rendered
- All elements responsive

#### Test Case 9: Prediction History
**Steps:**
1. Make several predictions
2. View dashboard
3. Check recent predictions table

**Expected Result:**
- All predictions listed
- Correct disease types
- Risk levels color-coded
- Timestamps accurate

#### Test Case 10: Analytics Chart
**Steps:**
1. Make predictions with different risk levels
2. Navigate to dashboard
3. View analytics section

**Expected Result:**
- Chart displays risk distribution
- Correct percentages
- Interactive tooltips work

## API Testing

### Using cURL

#### Test Registration API
```bash
curl -X POST http://localhost:5000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"apitest","email":"api@test.com","password":"test123"}'
```

**Expected:** `{"success": true, "message": "Registration successful"}`

#### Test Login API
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -c cookies.txt \
  -d '{"username":"apitest","password":"test123"}'
```

**Expected:** `{"success": true, "message": "Login successful"}`

#### Test Heart Prediction API
```bash
curl -X POST http://localhost:5000/predict/heart \
  -H "Content-Type: application/json" \
  -b cookies.txt \
  -d '{"age":55,"sex":1,"cp":2,"trestbps":130,"chol":250,"fbs":1,"restecg":0,"thalach":150,"exang":0,"oldpeak":1.5}'
```

**Expected:** Prediction result with success: true

#### Test History API
```bash
curl -X GET http://localhost:5000/history \
  -b cookies.txt
```

**Expected:** Array of predictions

#### Test Analytics API
```bash
curl -X GET http://localhost:5000/analytics \
  -b cookies.txt
```

**Expected:** Disease and risk distribution data

### Using Python

```python
import requests

BASE_URL = "http://localhost:5000"
session = requests.Session()

# Test registration
def test_registration():
    data = {
        "username": "pytest_user",
        "email": "pytest@test.com",
        "password": "test123"
    }
    response = session.post(f"{BASE_URL}/register", json=data)
    assert response.json()['success'] == True
    print("✓ Registration test passed")

# Test login
def test_login():
    data = {
        "username": "pytest_user",
        "password": "test123"
    }
    response = session.post(f"{BASE_URL}/login", json=data)
    assert response.json()['success'] == True
    print("✓ Login test passed")

# Test heart prediction
def test_heart_prediction():
    data = {
        "age": 55, "sex": 1, "cp": 2, "trestbps": 130,
        "chol": 250, "fbs": 1, "restecg": 0,
        "thalach": 150, "exang": 0, "oldpeak": 1.5
    }
    response = session.post(f"{BASE_URL}/predict/heart", json=data)
    result = response.json()
    assert result['success'] == True
    assert 'probability' in result
    assert 'risk_category' in result
    print("✓ Heart prediction test passed")

# Run tests
test_registration()
test_login()
test_heart_prediction()
print("\n✓ All API tests passed!")
```

## Model Testing

### Test Model Accuracy

```python
import joblib
import numpy as np
from sklearn.metrics import accuracy_score, classification_report

# Load model
model = joblib.load('models/heart_model.pkl')
scaler = joblib.load('models/heart_scaler.pkl')

# Test data
X_test = np.array([
    [55, 1, 2, 130, 250, 1, 0, 150, 0, 1.5],
    [45, 0, 1, 120, 200, 0, 0, 160, 0, 0.5]
])

# Scale and predict
X_test_scaled = scaler.transform(X_test)
predictions = model.predict(X_test_scaled)
probabilities = model.predict_proba(X_test_scaled)

print("Predictions:", predictions)
print("Probabilities:", probabilities)
```

### Test All Models

```bash
python -c "
import joblib
models = ['heart', 'diabetes', 'kidney', 'liver']
for m in models:
    try:
        model = joblib.load(f'models/{m}_model.pkl')
        print(f'✓ {m.capitalize()} model loaded successfully')
    except Exception as e:
        print(f'✗ {m.capitalize()} model failed: {e}')
"
```

## UI Testing

### Browser Compatibility

Test on:
- ✅ Chrome (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Edge (latest)

### Responsive Design

Test on:
- ✅ Mobile (375px width)
- ✅ Tablet (768px width)
- ✅ Desktop (1920px width)

### Accessibility Testing

1. **Keyboard Navigation**
   - Tab through all forms
   - Enter to submit
   - All interactive elements accessible

2. **Screen Reader**
   - Test with NVDA/JAWS
   - All images have alt text
   - Form labels properly associated

3. **Color Contrast**
   - Use WebAIM Contrast Checker
   - Ensure WCAG AA compliance

## Security Testing

### Authentication Security

1. **Password Hashing**
```python
# Check password is hashed in database
import sqlite3
conn = sqlite3.connect('database.db')
c = conn.cursor()
c.execute('SELECT password FROM users LIMIT 1')
password = c.fetchone()[0]
print(f"Password stored as: {password[:20]}...")
# Should see hashed value starting with pbkdf2:sha256
```

2. **Session Security**
   - Check session expires on logout
   - Cannot access protected routes without login
   - Session cookie has secure flags

### SQL Injection Testing

Try these inputs:
```
Username: admin' OR '1'='1
Password: ' OR '1'='1' --
```

**Expected:** Should fail gracefully, no SQL injection

### XSS Testing

Try these inputs:
```
Username: <script>alert('XSS')</script>
Bio: <img src=x onerror=alert('XSS')>
```

**Expected:** Should be escaped, no script execution

## Performance Testing

### Load Testing

```python
import requests
import time
import concurrent.futures

def make_request():
    response = requests.get('http://localhost:5000')
    return response.status_code

# Test with 100 concurrent requests
with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
    start = time.time()
    results = list(executor.map(lambda _: make_request(), range(100)))
    end = time.time()

print(f"Completed 100 requests in {end-start:.2f} seconds")
print(f"Success rate: {results.count(200)/len(results)*100}%")
```

### Response Time Testing

```python
import requests
import time

def test_response_time(url):
    start = time.time()
    response = requests.get(url)
    end = time.time()
    return end - start

endpoints = ['/', '/login', '/register', '/dashboard']
for endpoint in endpoints:
    rt = test_response_time(f'http://localhost:5000{endpoint}')
    print(f"{endpoint}: {rt*1000:.2f}ms")
```

## Test Checklist

### Before Release
- [ ] All authentication tests pass
- [ ] All prediction tests pass
- [ ] All API endpoints tested
- [ ] Models load correctly
- [ ] Database operations work
- [ ] UI responsive on all devices
- [ ] No console errors
- [ ] No security vulnerabilities
- [ ] Performance acceptable
- [ ] Documentation updated

### Regression Testing
Run after any code changes:
- [ ] User registration
- [ ] User login
- [ ] All 4 predictions
- [ ] Dashboard displays correctly
- [ ] History retrieves data
- [ ] Analytics chart renders

## Automated Testing

### Create test_app.py

```python
import unittest
import json
from app import app

class TestHealthAI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
    
    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_register(self):
        data = {
            'username': 'testuser',
            'email': 'test@test.com',
            'password': 'test123'
        }
        response = self.app.post('/register',
                                data=json.dumps(data),
                                content_type='application/json')
        # Note: May fail if user exists
        self.assertIn(response.status_code, [200, 400])
    
    def test_login_page(self):
        response = self.app.get('/login')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
```

Run: `python test_app.py`

## Troubleshooting Tests

### Models Not Loading
```bash
python train_all_models.py
```

### Database Locked
```bash
rm database.db
python app.py
```

### Port In Use
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

---

**Version:** 1.0.0  
**Last Updated:** 2024
