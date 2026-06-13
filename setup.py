"""
Setup Script for AI-Powered Multi-Disease Prediction System
"""

import os
import sys
import subprocess

def print_banner():
    print("="*80)
    print(" " * 15 + "AI-POWERED MULTI-DISEASE PREDICTION SYSTEM")
    print(" " * 25 + "Setup & Installation")
    print("="*80)
    print()

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✓ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def create_directories():
    """Create necessary directories"""
    print("\nCreating project directories...")
    directories = [
        'datasets',
        'models',
        'static/charts',
        'static/css',
        'static/js',
        'static/images',
        'ml',
        'templates'
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"  ✓ Created: {directory}")
        else:
            print(f"  • Exists: {directory}")

def install_dependencies():
    """Install Python dependencies"""
    print("\nInstalling dependencies...")
    print("This may take a few minutes...\n")
    
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'])
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("\n✓ All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error installing dependencies: {e}")
        return False

def train_models():
    """Train machine learning models"""
    print("\nTraining machine learning models...")
    print("This will take 3-5 minutes...\n")
    
    try:
        subprocess.check_call([sys.executable, 'train_all_models.py'])
        print("\n✓ All models trained successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error training models: {e}")
        return False

def verify_setup():
    """Verify that all components are in place"""
    print("\nVerifying setup...")
    
    checks = {
        'Database': 'database.db',
        'Heart Model': 'models/heart_model.pkl',
        'Diabetes Model': 'models/diabetes_model.pkl',
        'Kidney Model': 'models/kidney_model.pkl',
        'Liver Model': 'models/liver_model.pkl'
    }
    
    all_good = True
    for name, path in checks.items():
        if os.path.exists(path):
            print(f"  ✓ {name}: Found")
        else:
            print(f"  ✗ {name}: Not found")
            all_good = False
    
    return all_good

def print_next_steps():
    """Print next steps for user"""
    print("\n" + "="*80)
    print("SETUP COMPLETE!")
    print("="*80)
    print("\nNext Steps:")
    print("\n1. Start the application:")
    print("   python app.py")
    print("\n2. Open your browser:")
    print("   http://localhost:5000")
    print("\n3. Register an account and start predicting!")
    print("\n" + "="*80)
    print("\nFor help, see:")
    print("  - README.md (Complete documentation)")
    print("  - QUICKSTART.md (Quick start guide)")
    print("  - API_DOCUMENTATION.md (API reference)")
    print("\n" + "="*80)

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    print("\n" + "="*80)
    install_choice = input("\nInstall dependencies? (y/n): ").lower()
    if install_choice == 'y':
        if not install_dependencies():
            print("\n⚠ Setup incomplete. Please install dependencies manually.")
            sys.exit(1)
    else:
        print("Skipping dependency installation...")
    
    # Train models
    print("\n" + "="*80)
    train_choice = input("\nTrain machine learning models? (y/n): ").lower()
    if train_choice == 'y':
        if not train_models():
            print("\n⚠ Setup incomplete. Please train models manually.")
            sys.exit(1)
    else:
        print("Skipping model training...")
    
    # Verify setup
    print("\n" + "="*80)
    if verify_setup():
        print("\n✓ All components verified")
    else:
        print("\n⚠ Some components are missing. Please check above.")
    
    # Print next steps
    print_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
