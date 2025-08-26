# Rock vs Mine Prediction

## Project Overview
This project is a **predictive system** to classify underwater objects as **Rock 🪨** or **Mine 💣** using sonar frequency data.

## Dataset
- 60 features per object representing sonar signal frequencies
- Labels: Rock (R) / Mine (M)

## Tech Stack
- Python
- Scikit-learn (SVM classifier with RBF kernel, hyperparameter tuned)
- Joblib (Model saving & loading)
- Streamlit (Interactive web app)
- NumPy (Data handling)

## Features
- Predicts Rock or Mine for a single sonar input
- Input via **copy-paste of 60 frequencies** (easy, no manual typing)
- Instant prediction on web interface
- Rock 🪨 / Mine 💣 output displayed clearly
- Can be extended for batch CSV inputs

## Model Performance
- Train Accuracy: 96.99%
- Test Accuracy: 92.86%

## How to Run
1. Install dependencies:
```bash
pip install streamlit scikit-learn numpy joblib
