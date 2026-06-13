"""
Train All Machine Learning Models
Convenience script to train all disease prediction models at once
"""

import os
import sys
import subprocess

print("="*80)
print("AI-POWERED MULTI-DISEASE PREDICTION SYSTEM")
print("Training All Machine Learning Models")
print("="*80)

# Create necessary directories
directories = ['datasets', 'models', 'static/charts']
for directory in directories:
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"✓ Created directory: {directory}")

# List of training scripts
training_scripts = [
    ('ml/train_heart.py', 'Heart Disease'),
    ('ml/train_diabetes.py', 'Diabetes'),
    ('ml/train_kidney.py', 'Kidney Disease'),
    ('ml/train_liver.py', 'Liver Disease')
]

print("\n" + "="*80)
print("Starting Model Training Process")
print("="*80 + "\n")

successful_models = []
failed_models = []

for script, disease_name in training_scripts:
    print(f"\n{'='*80}")
    print(f"Training {disease_name} Model")
    print(f"{'='*80}")
    
    try:
        # Run the training script
        result = subprocess.run([sys.executable, script], check=True)
        successful_models.append(disease_name)
        print(f"\n✓ {disease_name} model trained successfully!")
    except subprocess.CalledProcessError as e:
        failed_models.append(disease_name)
        print(f"\n✗ Failed to train {disease_name} model")
        print(f"Error: {str(e)}")
    except FileNotFoundError:
        failed_models.append(disease_name)
        print(f"\n✗ Training script not found: {script}")

# Summary
print("\n" + "="*80)
print("TRAINING SUMMARY")
print("="*80)
print(f"\nTotal Models: {len(training_scripts)}")
print(f"Successful: {len(successful_models)}")
print(f"Failed: {len(failed_models)}")

if successful_models:
    print("\n✓ Successfully Trained Models:")
    for model in successful_models:
        print(f"  - {model}")

if failed_models:
    print("\n✗ Failed Models:")
    for model in failed_models:
        print(f"  - {model}")

print("\n" + "="*80)

if len(successful_models) == len(training_scripts):
    print("🎉 All models trained successfully!")
    print("You can now run the application: python app.py")
else:
    print("⚠ Some models failed to train. Please check the errors above.")

print("="*80)
