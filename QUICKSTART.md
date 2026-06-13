# Quick Start Guide

Get the AI-Powered Multi-Disease Prediction System up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- 2GB free disk space
- Internet connection (for initial setup)

## Installation Steps

### Step 1: Navigate to Project Directory

```bash
cd multi_disease_prediction
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected time:** 2-3 minutes

### Step 3: Train Machine Learning Models

```bash
python train_all_models.py
```

**Expected time:** 3-5 minutes

This will:
- Create necessary directories
- Generate sample datasets
- Train 4 disease prediction models
- Save trained models to `models/` directory
- Generate performance visualizations

### Step 4: Run the Application

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 5: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## First Time Usage

### 1. Register an Account

- Click "Get Started" or "Register" button
- Fill in your details:
  - Username
  - Email
  - Password
- Click "Register"

### 2. Login

- Enter your username and password
- Click "Login"

### 3. Access Dashboard

You'll be redirected to the dashboard where you can:
- View prediction cards for 4 diseases
- See recent predictions
- View analytics charts

### 4. Make Your First Prediction

**Example: Heart Disease Prediction**

1. Click "Predict" on Heart Disease card
2. Fill in the form with sample values:
   - Age: 55
   - Sex: Male
   - Chest Pain Type: 2
   - Resting Blood Pressure: 130
   - Cholesterol: 250
   - Fasting Blood Sugar: Yes
   - Resting ECG: 0
   - Maximum Heart Rate: 150
   - Exercise Angina: No
   - ST Depression: 1.5

3. Click "Predict Risk"
4. View your results with recommendations

## Sample Test Data

### Heart Disease
```
Age: 55, Sex: Male, CP: 2, Resting BP: 130
Cholesterol: 250, FBS: 1, Resting ECG: 0
Max Heart Rate: 150, Exercise Angina: 0, ST Depression: 1.5
```

### Diabetes
```
Pregnancies: 2, Glucose: 140, Blood Pressure: 80
Skin Thickness: 25, Insulin: 100, BMI: 28.5
Diabetes Pedigree: 0.5, Age: 45
```

### Kidney Disease
```
BP: 80, Specific Gravity: 1.020, Albumin: 1
Sugar: 0, Blood Glucose: 120, Blood Urea: 40
Serum Creatinine: 1.2, Sodium: 140, Potassium: 4.5
Hemoglobin: 12.5
```

### Liver Disease
```
Age: 50, Gender: Male, Total Bilirubin: 1.2
Direct Bilirubin: 0.4, Alkaline Phosphotase: 200
Alamine Aminotransferase: 40
Aspartate Aminotransferase: 35
Total Proteins: 7.0, Albumin: 4.0
```

## Troubleshooting

### Issue: Models not found

**Solution:**
```bash
python train_all_models.py
```

### Issue: Port 5000 already in use

**Solution:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

Or change the port in `app.py`:
```python
app.run(debug=True, port=5001)
```

### Issue: Database errors

**Solution:**
```bash
# Delete database and restart
rm database.db
python app.py
```

### Issue: Missing dependencies

**Solution:**
```bash
pip install --upgrade -r requirements.txt
```

## Project Structure Overview

```
multi_disease_prediction/
├── app.py                  # Main Flask application
├── train_all_models.py     # Train all ML models
├── requirements.txt        # Python dependencies
├── ml/                     # ML training scripts
├── models/                 # Trained models (generated)
├── datasets/               # Training data (generated)
├── templates/              # HTML pages
├── static/                 # CSS, JS, images
└── database.db            # SQLite database (generated)
```

## Next Steps

1. **Explore Features**
   - Try all 4 disease predictions
   - View your prediction history
   - Check analytics dashboard

2. **Customize**
   - Modify CSS in `static/css/style.css`
   - Update templates in `templates/`
   - Adjust models in `ml/` directory

3. **Deploy**
   - See `DEPLOYMENT.md` for production deployment
   - Configure environment variables
   - Set up HTTPS

## Useful Commands

```bash
# Start application
python app.py

# Train models
python train_all_models.py

# Check Python version
python --version

# List installed packages
pip list

# Update packages
pip install --upgrade -r requirements.txt
```

## Getting Help

- **Documentation:** See `README.md`
- **API Guide:** See `API_DOCUMENTATION.md`
- **Deployment:** See `DEPLOYMENT.md`

## Features Overview

✅ User Authentication  
✅ 4 Disease Predictions  
✅ Interactive Dashboard  
✅ Prediction History  
✅ Analytics Charts  
✅ Health Recommendations  
✅ Responsive Design  
✅ RESTful API  

## Security Notes

⚠️ **Important for Production:**

1. Change the secret key in `app.py`
2. Use environment variables for sensitive data
3. Enable HTTPS
4. Use a production database (PostgreSQL/MySQL)
5. Implement rate limiting

## Performance Tips

- Models are loaded at startup (may take 2-3 seconds)
- First prediction may be slower due to model initialization
- Use SSD storage for better performance
- Consider using Redis for caching in production

## System Requirements

**Minimum:**
- CPU: 2 cores
- RAM: 2GB
- Storage: 500MB

**Recommended:**
- CPU: 4 cores
- RAM: 4GB
- Storage: 1GB SSD

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Mobile Support

✅ Fully responsive design works on:
- iOS (Safari, Chrome)
- Android (Chrome, Firefox)
- Tablets

---

**Congratulations!** 🎉

You now have a fully functional AI-powered disease prediction system!

For advanced configuration and deployment options, check out:
- `README.md` - Complete documentation
- `DEPLOYMENT.md` - Production deployment guide
- `API_DOCUMENTATION.md` - API reference

**Happy Predicting!** 🏥🤖

---

**Version:** 1.0.0  
**Last Updated:** 2024
