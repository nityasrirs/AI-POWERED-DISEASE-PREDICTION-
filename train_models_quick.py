"""
Quick Model Training Script (Without XGBoost)
Train all 4 disease prediction models using available libraries
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

# Create directories
os.makedirs('datasets', exist_ok=True)
os.makedirs('models', exist_ok=True)
os.makedirs('static/charts', exist_ok=True)

print("="*80)
print("QUICK MODEL TRAINING - AI DISEASE PREDICTION SYSTEM")
print("="*80)

# 1. HEART DISEASE MODEL
print("\n[1/4] Training Heart Disease Model...")
np.random.seed(42)
n_samples = 1000

heart_data = {
    'age': np.random.randint(30, 80, n_samples),
    'sex': np.random.randint(0, 2, n_samples),
    'cp': np.random.randint(0, 4, n_samples),
    'trestbps': np.random.randint(90, 200, n_samples),
    'chol': np.random.randint(120, 400, n_samples),
    'fbs': np.random.randint(0, 2, n_samples),
    'restecg': np.random.randint(0, 3, n_samples),
    'thalach': np.random.randint(70, 200, n_samples),
    'exang': np.random.randint(0, 2, n_samples),
    'oldpeak': np.random.uniform(0, 6, n_samples)
}

df_heart = pd.DataFrame(heart_data)
df_heart['target'] = ((df_heart['age'] > 55) & (df_heart['chol'] > 240) & (df_heart['thalach'] < 120)).astype(int)
df_heart['target'] = df_heart['target'] | ((df_heart['cp'] > 2) & (df_heart['trestbps'] > 140)).astype(int)
df_heart.to_csv('datasets/heart.csv', index=False)

X = df_heart.drop('target', axis=1)
y = df_heart['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test_scaled))

joblib.dump(model, 'models/heart_model.pkl')
joblib.dump(scaler, 'models/heart_scaler.pkl')
print(f"✓ Heart Disease Model trained - Accuracy: {accuracy:.4f}")

# 2. DIABETES MODEL
print("\n[2/4] Training Diabetes Model...")
diabetes_data = {
    'pregnancies': np.random.randint(0, 15, n_samples),
    'glucose': np.random.randint(70, 200, n_samples),
    'blood_pressure': np.random.randint(60, 120, n_samples),
    'skin_thickness': np.random.randint(10, 60, n_samples),
    'insulin': np.random.randint(0, 300, n_samples),
    'bmi': np.random.uniform(18, 50, n_samples),
    'dpf': np.random.uniform(0.1, 2.5, n_samples),
    'age': np.random.randint(20, 80, n_samples)
}

df_diabetes = pd.DataFrame(diabetes_data)
df_diabetes['outcome'] = ((df_diabetes['glucose'] > 140) & (df_diabetes['bmi'] > 30) & (df_diabetes['age'] > 40)).astype(int)
df_diabetes.to_csv('datasets/diabetes.csv', index=False)

X = df_diabetes.drop('outcome', axis=1)
y = df_diabetes['outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test_scaled))

joblib.dump(model, 'models/diabetes_model.pkl')
joblib.dump(scaler, 'models/diabetes_scaler.pkl')
print(f"✓ Diabetes Model trained - Accuracy: {accuracy:.4f}")

# 3. KIDNEY DISEASE MODEL
print("\n[3/4] Training Kidney Disease Model...")
kidney_data = {
    'blood_pressure': np.random.randint(60, 140, n_samples),
    'specific_gravity': np.random.uniform(1.005, 1.030, n_samples),
    'albumin': np.random.randint(0, 5, n_samples),
    'sugar': np.random.randint(0, 5, n_samples),
    'blood_glucose_random': np.random.randint(70, 300, n_samples),
    'blood_urea': np.random.randint(10, 150, n_samples),
    'serum_creatinine': np.random.uniform(0.5, 10, n_samples),
    'sodium': np.random.randint(100, 160, n_samples),
    'potassium': np.random.uniform(2.5, 7, n_samples),
    'hemoglobin': np.random.uniform(5, 18, n_samples)
}

df_kidney = pd.DataFrame(kidney_data)
df_kidney['classification'] = ((df_kidney['blood_urea'] > 50) & (df_kidney['serum_creatinine'] > 1.5) & (df_kidney['hemoglobin'] < 10)).astype(int)
df_kidney.to_csv('datasets/kidney.csv', index=False)

X = df_kidney.drop('classification', axis=1)
y = df_kidney['classification']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test_scaled))

joblib.dump(model, 'models/kidney_model.pkl')
joblib.dump(scaler, 'models/kidney_scaler.pkl')
print(f"✓ Kidney Disease Model trained - Accuracy: {accuracy:.4f}")

# 4. LIVER DISEASE MODEL
print("\n[4/4] Training Liver Disease Model...")
liver_data = {
    'age': np.random.randint(20, 80, n_samples),
    'gender': np.random.randint(0, 2, n_samples),
    'total_bilirubin': np.random.uniform(0.4, 3, n_samples),
    'direct_bilirubin': np.random.uniform(0.1, 2, n_samples),
    'alkaline_phosphotase': np.random.randint(100, 500, n_samples),
    'alamine_aminotransferase': np.random.randint(10, 200, n_samples),
    'aspartate_aminotransferase': np.random.randint(10, 300, n_samples),
    'total_proteins': np.random.uniform(4, 10, n_samples),
    'albumin': np.random.uniform(2, 6, n_samples)
}

df_liver = pd.DataFrame(liver_data)
df_liver['dataset'] = ((df_liver['total_bilirubin'] > 1.5) & (df_liver['alamine_aminotransferase'] > 50) & (df_liver['aspartate_aminotransferase'] > 50)).astype(int)
df_liver.to_csv('datasets/liver.csv', index=False)

X = df_liver.drop('dataset', axis=1)
y = df_liver['dataset']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test_scaled))

joblib.dump(model, 'models/liver_model.pkl')
joblib.dump(scaler, 'models/liver_scaler.pkl')
print(f"✓ Liver Disease Model trained - Accuracy: {accuracy:.4f}")

print("\n" + "="*80)
print("✓ ALL MODELS TRAINED SUCCESSFULLY!")
print("="*80)
print("\nModels saved in 'models/' directory:")
print("  - heart_model.pkl & heart_scaler.pkl")
print("  - diabetes_model.pkl & diabetes_scaler.pkl")
print("  - kidney_model.pkl & kidney_scaler.pkl")
print("  - liver_model.pkl & liver_scaler.pkl")
print("\nRestart the Flask app to use the models!")
