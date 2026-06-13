# API Documentation

Complete API documentation for the AI-Powered Multi-Disease Prediction System.

## Base URL
```
http://localhost:5000
```

## Authentication

The API uses session-based authentication. Users must login to access prediction endpoints.

## Endpoints

### 1. User Registration

**Endpoint:** `POST /register`

**Description:** Register a new user account

**Request Body:**
```json
{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password123"
}
```

**Response (Success):**
```json
{
    "success": true,
    "message": "Registration successful"
}
```

**Response (Error):**
```json
{
    "success": false,
    "message": "Username or email already exists"
}
```

**Status Codes:**
- `200 OK` - Successful registration
- `400 Bad Request` - Invalid input

---

### 2. User Login

**Endpoint:** `POST /login`

**Description:** Authenticate user and create session

**Request Body:**
```json
{
    "username": "john_doe",
    "password": "secure_password123"
}
```

**Response (Success):**
```json
{
    "success": true,
    "message": "Login successful"
}
```

**Response (Error):**
```json
{
    "success": false,
    "message": "Invalid credentials"
}
```

**Status Codes:**
- `200 OK` - Successful login
- `401 Unauthorized` - Invalid credentials

---

### 3. Heart Disease Prediction

**Endpoint:** `POST /predict/heart`

**Description:** Predict heart disease risk

**Authentication:** Required

**Request Body:**
```json
{
    "age": 55,
    "sex": 1,
    "cp": 2,
    "trestbps": 130,
    "chol": 250,
    "fbs": 1,
    "restecg": 0,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 1.5
}
```

**Field Descriptions:**
- `age`: Age in years (integer)
- `sex`: 1 = Male, 0 = Female
- `cp`: Chest pain type (0-3)
- `trestbps`: Resting blood pressure (mm Hg)
- `chol`: Serum cholesterol (mg/dl)
- `fbs`: Fasting blood sugar > 120 mg/dl (1 = true, 0 = false)
- `restecg`: Resting ECG results (0-2)
- `thalach`: Maximum heart rate achieved
- `exang`: Exercise induced angina (1 = yes, 0 = no)
- `oldpeak`: ST depression induced by exercise

**Response:**
```json
{
    "success": true,
    "prediction": 1,
    "probability": 75.5,
    "risk_category": "High Risk",
    "recommendations": [
        "Immediate medical consultation",
        "Medication review",
        "Lifestyle changes",
        "Emergency plan"
    ]
}
```

---

### 4. Diabetes Prediction

**Endpoint:** `POST /predict/diabetes`

**Description:** Predict diabetes risk

**Authentication:** Required

**Request Body:**
```json
{
    "pregnancies": 2,
    "glucose": 140,
    "bloodPressure": 80,
    "skinThickness": 25,
    "insulin": 100,
    "bmi": 28.5,
    "diabetesPedigree": 0.5,
    "age": 45
}
```

**Field Descriptions:**
- `pregnancies`: Number of times pregnant
- `glucose`: Plasma glucose concentration
- `bloodPressure`: Diastolic blood pressure (mm Hg)
- `skinThickness`: Triceps skin fold thickness (mm)
- `insulin`: 2-Hour serum insulin (mu U/ml)
- `bmi`: Body mass index (weight in kg/(height in m)^2)
- `diabetesPedigree`: Diabetes pedigree function
- `age`: Age in years

**Response:**
```json
{
    "success": true,
    "prediction": 0,
    "probability": 35.2,
    "risk_category": "Medium Risk",
    "recommendations": [
        "Consult endocrinologist",
        "Reduce sugar intake",
        "Weight management",
        "Regular testing"
    ]
}
```

---

### 5. Kidney Disease Prediction

**Endpoint:** `POST /predict/kidney`

**Description:** Predict chronic kidney disease risk

**Authentication:** Required

**Request Body:**
```json
{
    "bp": 80,
    "sg": 1.020,
    "al": 1,
    "su": 0,
    "bgr": 120,
    "bu": 40,
    "sc": 1.2,
    "sod": 140,
    "pot": 4.5,
    "hemo": 12.5
}
```

**Field Descriptions:**
- `bp`: Blood pressure (mm/Hg)
- `sg`: Specific gravity
- `al`: Albumin level (0-5)
- `su`: Sugar level (0-5)
- `bgr`: Blood glucose random (mg/dl)
- `bu`: Blood urea (mg/dl)
- `sc`: Serum creatinine (mg/dl)
- `sod`: Sodium (mEq/L)
- `pot`: Potassium (mEq/L)
- `hemo`: Hemoglobin (g/dl)

**Response:**
```json
{
    "success": true,
    "prediction": 0,
    "probability": 20.8,
    "risk_category": "Low Risk",
    "recommendations": [
        "Stay hydrated",
        "Healthy diet",
        "Regular checkups"
    ]
}
```

---

### 6. Liver Disease Prediction

**Endpoint:** `POST /predict/liver`

**Description:** Predict liver disease risk

**Authentication:** Required

**Request Body:**
```json
{
    "age": 50,
    "gender": 1,
    "totalBilirubin": 1.2,
    "directBilirubin": 0.4,
    "alkalinePhosphotase": 200,
    "alamineAminotransferase": 40,
    "aspartateAminotransferase": 35,
    "totalProteins": 7.0,
    "albumin": 4.0
}
```

**Field Descriptions:**
- `age`: Age in years
- `gender`: 1 = Male, 0 = Female
- `totalBilirubin`: Total bilirubin (mg/dL)
- `directBilirubin`: Direct bilirubin (mg/dL)
- `alkalinePhosphotase`: Alkaline phosphotase (IU/L)
- `alamineAminotransferase`: Alamine aminotransferase (IU/L)
- `aspartateAminotransferase`: Aspartate aminotransferase (IU/L)
- `totalProteins`: Total proteins (g/dL)
- `albumin`: Albumin (g/dL)

**Response:**
```json
{
    "success": true,
    "prediction": 1,
    "probability": 65.3,
    "risk_category": "Medium Risk",
    "recommendations": [
        "Consult hepatologist",
        "Liver function tests",
        "Avoid toxins",
        "Weight management"
    ]
}
```

---

### 7. Prediction History

**Endpoint:** `GET /history`

**Description:** Retrieve user's prediction history

**Authentication:** Required

**Response:**
```json
{
    "success": true,
    "data": [
        {
            "id": 1,
            "disease_type": "Heart Disease",
            "risk_percentage": 75.5,
            "risk_category": "High Risk",
            "created_at": "2024-01-15 10:30:00"
        },
        {
            "id": 2,
            "disease_type": "Diabetes",
            "risk_percentage": 35.2,
            "risk_category": "Medium Risk",
            "created_at": "2024-01-14 15:45:00"
        }
    ]
}
```

---

### 8. Analytics Data

**Endpoint:** `GET /analytics`

**Description:** Get user analytics and statistics

**Authentication:** Required

**Response:**
```json
{
    "success": true,
    "disease_distribution": {
        "Heart Disease": 5,
        "Diabetes": 3,
        "Kidney Disease": 2,
        "Liver Disease": 1
    },
    "risk_distribution": {
        "Low Risk": 4,
        "Medium Risk": 5,
        "High Risk": 2
    }
}
```

---

### 9. Logout

**Endpoint:** `GET /logout`

**Description:** End user session

**Authentication:** Required

**Response:** Redirects to homepage

---

## Error Responses

### Standard Error Format
```json
{
    "success": false,
    "message": "Error description here"
}
```

### Common Error Codes
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Authentication required
- `404 Not Found` - Endpoint not found
- `500 Internal Server Error` - Server error

---

## Rate Limiting

Currently, the API does not implement rate limiting. In production, consider implementing:
- Maximum 100 requests per hour per user
- Maximum 10 predictions per day per user

---

## Example Usage (cURL)

### Register
```bash
curl -X POST http://localhost:5000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"john_doe","email":"john@example.com","password":"password123"}'
```

### Login
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -c cookies.txt \
  -d '{"username":"john_doe","password":"password123"}'
```

### Predict Heart Disease
```bash
curl -X POST http://localhost:5000/predict/heart \
  -H "Content-Type: application/json" \
  -b cookies.txt \
  -d '{"age":55,"sex":1,"cp":2,"trestbps":130,"chol":250,"fbs":1,"restecg":0,"thalach":150,"exang":0,"oldpeak":1.5}'
```

---

## Example Usage (Python)

```python
import requests

# Base URL
BASE_URL = "http://localhost:5000"

# Create session
session = requests.Session()

# Register
register_data = {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "password123"
}
response = session.post(f"{BASE_URL}/register", json=register_data)
print(response.json())

# Login
login_data = {
    "username": "john_doe",
    "password": "password123"
}
response = session.post(f"{BASE_URL}/login", json=login_data)
print(response.json())

# Make prediction
heart_data = {
    "age": 55,
    "sex": 1,
    "cp": 2,
    "trestbps": 130,
    "chol": 250,
    "fbs": 1,
    "restecg": 0,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 1.5
}
response = session.post(f"{BASE_URL}/predict/heart", json=heart_data)
print(response.json())

# Get history
response = session.get(f"{BASE_URL}/history")
print(response.json())
```

---

## Example Usage (JavaScript)

```javascript
const BASE_URL = 'http://localhost:5000';

// Login
async function login() {
    const response = await fetch(`${BASE_URL}/login`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            username: 'john_doe',
            password: 'password123'
        })
    });
    return await response.json();
}

// Make prediction
async function predictHeart(data) {
    const response = await fetch(`${BASE_URL}/predict/heart`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    return await response.json();
}

// Usage
login().then(() => {
    const heartData = {
        age: 55,
        sex: 1,
        cp: 2,
        trestbps: 130,
        chol: 250,
        fbs: 1,
        restecg: 0,
        thalach: 150,
        exang: 0,
        oldpeak: 1.5
    };
    return predictHeart(heartData);
}).then(result => {
    console.log(result);
});
```

---

**Version:** 1.0.0  
**Last Updated:** 2024
