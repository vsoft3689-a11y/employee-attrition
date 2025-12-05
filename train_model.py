"""
ML Model Training Script for Employee Attrition Prediction

This script trains a machine learning model on HR data and saves it for use in the Django application.
You can use the IBM HR Analytics Employee Attrition dataset from Kaggle.

Usage:
    python train_model.py --data path/to/dataset.csv
    or
    python train_model.py  (will use sample data generation if dataset not found)
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE
import joblib
import os
import argparse
from pathlib import Path


def load_or_generate_data(data_path=None):
    """Load dataset or generate sample data if not available"""
    if data_path and os.path.exists(data_path):
        df = pd.read_csv(data_path)
        print(f"Loaded dataset from {data_path}")
        return df
    
    # Generate sample data for demonstration
    print("Dataset not found. Generating sample data for demonstration...")
    np.random.seed(42)
    n_samples = 1000
    
    data = {
        'Age': np.random.randint(22, 60, n_samples),
        'Gender': np.random.choice(['Male', 'Female', 'Other'], n_samples),
        'Department': np.random.choice(['Sales', 'Research & Development', 'Human Resources'], n_samples),
        'JobRole': np.random.choice([
            'Sales Executive', 'Research Scientist', 'Laboratory Technician',
            'Manufacturing Director', 'Healthcare Representative', 'Manager',
            'Sales Representative', 'Research Director', 'Human Resources'
        ], n_samples),
        'YearsAtCompany': np.random.randint(0, 20, n_samples),
        'YearsInCurrentRole': np.random.randint(0, 15, n_samples),
        'MonthlyIncome': np.random.randint(2000, 20000, n_samples),
        'TotalWorkingYears': np.random.randint(0, 30, n_samples),
        'Education': np.random.choice([1, 2, 3, 4, 5], n_samples),
        'JobSatisfaction': np.random.choice([1, 2, 3, 4], n_samples),
        'EnvironmentSatisfaction': np.random.choice([1, 2, 3, 4], n_samples),
        'WorkLifeBalance': np.random.choice([1, 2, 3, 4], n_samples),
        'BusinessTravel': np.random.choice(['Non-Travel', 'Travel_Rarely', 'Travel_Frequently'], n_samples),
        'DistanceFromHome': np.round(np.random.uniform(1, 30, n_samples), 1),
        'OverTime': np.random.choice(['Yes', 'No'], n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Generate target variable (Attrition) based on some logic
    attrition_prob = (
        (df['JobSatisfaction'] < 2).astype(int) * 0.3 +
        (df['EnvironmentSatisfaction'] < 2).astype(int) * 0.2 +
        (df['WorkLifeBalance'] < 2).astype(int) * 0.2 +
        (df['OverTime'] == 'Yes').astype(int) * 0.15 +
        (df['MonthlyIncome'] < 5000).astype(int) * 0.1 +
        (df['YearsInCurrentRole'] > 7).astype(int) * 0.05
    )
    df['Attrition'] = (np.random.random(n_samples) < attrition_prob).map({True: 'Yes', False: 'No'})
    
    print(f"Generated {n_samples} sample records")
    return df


def prepare_features(df):
    """Prepare features for model training"""
    # Map column names to match our form fields
    feature_mapping = {
        'Age': 'age',
        'Gender': 'gender',
        'Department': 'department',
        'JobRole': 'job_role',
        'YearsAtCompany': 'years_at_company',
        'YearsInCurrentRole': 'years_in_current_role',
        'MonthlyIncome': 'monthly_income',
        'TotalWorkingYears': 'total_working_years',
        'Education': 'education_level',
        'JobSatisfaction': 'job_satisfaction',
        'EnvironmentSatisfaction': 'environment_satisfaction',
        'WorkLifeBalance': 'work_life_balance',
        'BusinessTravel': 'business_travel',
        'DistanceFromHome': 'distance_from_home',
        'OverTime': 'over_time',
    }
    
    # Rename columns if they exist
    for old_name, new_name in feature_mapping.items():
        if old_name in df.columns:
            df = df.rename(columns={old_name: new_name})
    
    # Select features
    feature_columns = [
        'age', 'gender', 'department', 'job_role', 'years_at_company',
        'years_in_current_role', 'monthly_income', 'total_working_years',
        'education_level', 'job_satisfaction', 'environment_satisfaction',
        'work_life_balance', 'business_travel', 'distance_from_home', 'over_time'
    ]
    
    # Ensure all columns exist
    missing_cols = [col for col in feature_columns if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing columns in dataset: {missing_cols}")
    
    X = df[feature_columns].copy()
    y = df['Attrition'].map({'Yes': 1, 'No': 0}) if 'Attrition' in df.columns else None
    
    return X, y


def create_preprocessing_pipeline(categorical_features, numerical_features):
    """Create preprocessing pipeline for categorical and numerical features"""
    # Create preprocessing pipeline
    # Note: Categorical features should be encoded before passing to preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numerical_features),
            ('cat', 'passthrough', categorical_features),  # Already encoded, just pass through
        ],
        remainder='drop'
    )
    
    return preprocessor


def train_and_evaluate_models(X, y, categorical_features, numerical_features):
    """Train multiple models and select the best one"""
    # Encode categorical features first
    label_encoders = {}
    X_encoded = X.copy()
    
    for col in categorical_features:
        le = LabelEncoder()
        X_encoded[col] = le.fit_transform(X[col].astype(str))
        label_encoders[col] = le
    
    # Create preprocessor (expects encoded categoricals)
    preprocessor = create_preprocessing_pipeline(categorical_features, numerical_features)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_encoded, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Prepare data for preprocessing
    X_train_processed = preprocessor.fit_transform(X_train)
    X_test_processed = preprocessor.transform(X_test)
    
    # Apply SMOTE to balance the classes
    print(f"\nClass distribution before SMOTE:")
    print(f"Class 0 (No Attrition): {(y_train == 0).sum()}")
    print(f"Class 1 (Attrition): {(y_train == 1).sum()}")
    
    smote = SMOTE(random_state=42)
    X_train_balanced, y_train_balanced = smote.fit_resample(X_train_processed, y_train)
    
    print(f"\nClass distribution after SMOTE:")
    print(f"Class 0 (No Attrition): {(y_train_balanced == 0).sum()}")
    print(f"Class 1 (Attrition): {(y_train_balanced == 1).sum()}")
    
    models = {
        'Random Forest': RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            class_weight='balanced_subsample',
            n_jobs=-1
        ),
        'Logistic Regression': LogisticRegression(
            random_state=42,
            max_iter=2000,
            class_weight='balanced',
            C=1.0,
            solver='lbfgs'
        ),
    }
    
    results = {}
    
    for name, model in models.items():
        print(f"\n{'='*50}")
        print(f"Training {name}...")
        print(f"{'='*50}")
        
        # Train model on balanced data
        model.fit(X_train_balanced, y_train_balanced)
        
        # Predictions
        y_pred = model.predict(X_test_processed)
        y_pred_proba = model.predict_proba(X_test_processed)[:, 1]
        
        # Metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, zero_division=0)
        recall = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        
        results[name] = {
            'model': model,
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1,
        }
        
        print(f"Accuracy: {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall: {recall:.4f}")
        print(f"F1-Score: {f1:.4f}")
        print(f"\nClassification Report:\n{classification_report(y_test, y_pred)}")
    
    # Select best model based on F1 score
    best_model_name = max(results, key=lambda x: results[x]['f1'])
    best_model = results[best_model_name]['model']
    
    print(f"\n{'='*50}")
    print(f"Best Model: {best_model_name}")
    print(f"F1-Score: {results[best_model_name]['f1']:.4f}")
    print(f"{'='*50}\n")
    
    return best_model, preprocessor, label_encoders


def save_model(model, preprocessor, label_encoders, model_dir='models'):
    """Save model, preprocessor, and encoders"""
    os.makedirs(model_dir, exist_ok=True)
    
    # Save model
    model_path = os.path.join(model_dir, 'attrition_model.pkl')
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")
    
    # Save preprocessor
    preprocessor_path = os.path.join(model_dir, 'preprocess_pipeline.pkl')
    joblib.dump(preprocessor, preprocessor_path)
    print(f"Preprocessor saved to {preprocessor_path}")
    
    # Save label encoders
    encoders_path = os.path.join(model_dir, 'label_encoders.pkl')
    joblib.dump(label_encoders, encoders_path)
    print(f"Label encoders saved to {encoders_path}")


def main():
    parser = argparse.ArgumentParser(description='Train Employee Attrition Prediction Model')
    parser.add_argument('--data', type=str, help='Path to CSV dataset file')
    args = parser.parse_args()
    
    # Load data
    df = load_or_generate_data(args.data)
    
    # Prepare features
    X, y = prepare_features(df)
    
    if y is None:
        print("Warning: No target variable found. Generating sample target...")
        y = (np.random.random(len(X)) < 0.16).astype(int)  # ~16% attrition rate
    
    print(f"\nDataset shape: {X.shape}")
    print(f"Attrition rate: {y.mean():.2%}")
    
    # Define feature types
    categorical_features = ['gender', 'department', 'job_role', 'business_travel', 'over_time']
    numerical_features = [
        'age', 'years_at_company', 'years_in_current_role', 'monthly_income',
        'total_working_years', 'education_level', 'job_satisfaction',
        'environment_satisfaction', 'work_life_balance', 'distance_from_home'
    ]
    
    # Train models (preprocessor is created inside this function)
    model, preprocessor, label_encoders = train_and_evaluate_models(
        X, y, categorical_features, numerical_features
    )
    
    # Save model
    save_model(model, preprocessor, label_encoders)
    
    print("\nModel training completed successfully!")
    print("You can now use the model in the Django application.")


if __name__ == '__main__':
    main()

