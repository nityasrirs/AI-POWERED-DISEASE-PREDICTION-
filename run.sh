#!/bin/bash
# Linux/Mac shell script to run the application

echo "==============================================="
echo "AI-Powered Multi-Disease Prediction System"
echo "==============================================="
echo ""

# Check if models exist
if [ ! -f "models/heart_model.pkl" ]; then
    echo "Warning: Models not found!"
    echo "Please run: python train_all_models.py"
    echo ""
    exit 1
fi

echo "Starting Flask application..."
echo ""
echo "Open your browser and navigate to:"
echo "http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
