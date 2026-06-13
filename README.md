# AI-Powered Multi-Disease Risk Prediction System

A comprehensive machine learning web application that predicts the risk of four major diseases: Heart Disease, Diabetes, Chronic Kidney Disease, and Liver Disease using advanced AI algorithms.

## 🌟 Features

### Disease Prediction Modules
- **Heart Disease Prediction** - Cardiovascular risk assessment
- **Diabetes Prediction** - Blood glucose and metabolic analysis
- **Kidney Disease Prediction** - Renal function evaluation
- **Liver Disease Prediction** - Hepatic health assessment

### Core Functionality
- ✅ User Authentication (Registration/Login with password hashing)
- ✅ Interactive Dashboard with analytics
- ✅ Real-time disease risk prediction
- ✅ Risk categorization (Low/Medium/High)
- ✅ Personalized health recommendations
- ✅ Prediction history tracking
- ✅ Data visualization with Chart.js
- ✅ Responsive design (mobile-friendly)
- ✅ Modern glassmorphism UI
- ✅ RESTful API endpoints

### Machine Learning Pipeline
- Multiple algorithm comparison
- Automated best model selection
- Feature scaling and engineering
- Train-test splitting
- Comprehensive evaluation metrics

## 📁 Project Structure

```
multi_disease_prediction/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── database.db                 # SQLite database
├── datasets/                   # Training datasets
│   ├── heart.csv
│   ├── diabetes.csv
│   ├── kidney.csv
│   └── liver.csv
├── models/                     # Trained ML models
│   ├── heart_model.pkl
│   ├── diabetes_model.pkl
│   ├── kidney_model.pkl
│   └── liver_model.pkl
├── ml/                         # Machine learning scripts
│   ├── train_heart.py
│   ├── train_diabetes.py
│   ├── train_kidney.py
│   └── train_liver.py
├── static/                     # Static assets
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── prediction.js
│   └── charts/
│       └── (generated charts)
└── templates/                  # HTML templates
    ├── index.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── heart.html
    ├── diabetes.html
    ├── kidney.html
    └── liver.html
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download Project


```bash
cd multi_disease_prediction
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Train Machine Learning Models
```bash
cd ml
python train_heart.py
python train_diabetes.py
python train_kidney.py
python train_liver.py
cd ..
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

## 🧠 Machine Learning Models

### Algorithms Compared
1. **Logistic Regression**
2. **Decision Tree**
3. **Random Forest**
4. **Gradient Boosting**
5. **XGBoost**
6. **Support Vector Machine (SVM)**
7. **K-Nearest Neighbors (KNN)**
8. **Naive Bayes**

### Evaluation Metrics
- **Accuracy** - Overall correctness
- **Precision** - Positive prediction accuracy
- **Recall** - True positive rate
- **F1 Score** - Harmonic mean of precision and recall
- **ROC AUC** - Area under ROC curve

## 📊 Input Parameters

### Heart Disease
- Age, Sex, Chest Pain Type
- Resting Blood Pressure, Cholesterol
- Fasting Blood Sugar, ECG Result
- Maximum Heart Rate, Exercise Angina
- ST Depression

### Diabetes
- Pregnancies, Glucose
- Blood Pressure, Skin Thickness
- Insulin, BMI
- Diabetes Pedigree Function, Age

### Kidney Disease
- Blood Pressure, Specific Gravity
- Albumin, Sugar
- Blood Glucose Random, Blood Urea
- Serum Creatinine, Sodium
- Potassium, Hemoglobin

### Liver Disease
- Age, Gender
- Total Bilirubin, Direct Bilirubin
- Alkaline Phosphotase
- Alamine Aminotransferase
- Aspartate Aminotransferase
- Total Proteins, Albumin

## 🔌 API Endpoints

### Authentication
- `POST /register` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Predictions
- `POST /predict/heart` - Heart disease prediction
- `POST /predict/diabetes` - Diabetes prediction
- `POST /predict/kidney` - Kidney disease prediction
- `POST /predict/liver` - Liver disease prediction

### Data Retrieval
- `GET /history` - User prediction history
- `GET /analytics` - User analytics data

## 🎨 Technology Stack

### Frontend
- HTML5 & CSS3
- JavaScript (ES6+)
- Bootstrap 5
- Chart.js
- Font Awesome Icons

### Backend
- Python 3.8+
- Flask Web Framework
- SQLite Database

### Machine Learning
- Pandas - Data manipulation
- NumPy - Numerical computing
- Scikit-learn - ML algorithms
- XGBoost - Gradient boosting
- Joblib - Model serialization
- Matplotlib & Seaborn - Visualization

## 💾 Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- email (Unique)
- password (Hashed)
- created_at (Timestamp)

### Predictions Table
- id (Primary Key)
- user_id (Foreign Key)
- disease_type
- input_data
- prediction_result
- risk_percentage
- risk_category
- created_at (Timestamp)

## 🔒 Security Features
- Password hashing using Werkzeug
- Session management
- Login required decorators
- SQL injection prevention
- XSS protection

## 📱 Responsive Design
- Mobile-first approach
- Tablet optimized
- Desktop enhanced
- Touch-friendly interface

## 🎯 Risk Categories

### Low Risk (0-30%)
- Green indicator
- Preventive recommendations
- Regular monitoring advised

### Medium Risk (31-70%)
- Yellow indicator
- Medical consultation suggested
- Lifestyle modifications recommended

### High Risk (71-100%)
- Red indicator
- Immediate medical attention required
- Strict health protocols advised

## 📈 Model Performance

Each model is automatically evaluated and the best-performing model is selected based on accuracy. Performance visualizations are generated and saved in `static/charts/`.

## 🛠️ Customization

### Adding New Diseases
1. Create training script in `ml/`
2. Add dataset to `datasets/`
3. Create prediction template in `templates/`
4. Add prediction route in `app.py`
5. Update navigation and dashboard

### Modifying UI Theme
Edit `static/css/style.css` and modify CSS variables:
```css
:root {
    --primary-color: #0d6efd;
    --secondary-color: #6c757d;
    /* ... more variables */
}
```

## 🐛 Troubleshooting

### Models Not Loading
Ensure you've trained all models by running the training scripts in the `ml/` directory.

### Database Errors
Delete `database.db` and restart the application to reinitialize the database.

### Port Already in Use
Change the port in `app.py`:
```python
app.run(debug=True, port=5001)
```

## 📝 Future Enhancements
- [ ] PDF report generation
- [ ] Email notifications
- [ ] Multi-language support
- [ ] Advanced data visualization
- [ ] Integration with wearable devices
- [ ] Telemedicine features
- [ ] AI health chatbot

## 👥 Contributing
Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

## 📄 License
This project is licensed under the MIT License.

## ⚠️ Disclaimer
This application is for educational and informational purposes only. It should NOT be used as a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified health providers with any questions regarding medical conditions.

## 📞 Support
For issues and questions:
- Create an issue on GitHub
- Email: support@healthai.com

## 🙏 Acknowledgments
- Medical datasets from UCI Machine Learning Repository
- Bootstrap team for the UI framework
- Scikit-learn community for ML tools
- Flask community for the web framework

---

Made with ❤️ for better healthcare through AI

**Version:** 1.0.0  
**Last Updated:** 2024
