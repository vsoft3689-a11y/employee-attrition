"""
ML Model loading and prediction utilities
"""
import os
import joblib
import pandas as pd
import numpy as np
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

# Global variables to store loaded model, preprocessor, and encoders
_model = None
_preprocessor = None
_label_encoders = None


def load_model():
    """Load the ML model, preprocessor, and label encoders once at startup"""
    global _model, _preprocessor, _label_encoders
    
    if _model is None or _preprocessor is None:
        try:
            model_path = settings.MODEL_FILE
            preprocessor_path = settings.PREPROCESSOR_FILE
            encoders_path = settings.MODEL_DIR / 'label_encoders.pkl'
            
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model file not found: {model_path}")
            if not os.path.exists(preprocessor_path):
                raise FileNotFoundError(f"Preprocessor file not found: {preprocessor_path}")
            
            _model = joblib.load(model_path)
            _preprocessor = joblib.load(preprocessor_path)
            
            if os.path.exists(encoders_path):
                _label_encoders = joblib.load(encoders_path)
            else:
                logger.warning("Label encoders file not found. Using default encoding.")
                _label_encoders = {}
            
            logger.info("ML model and preprocessor loaded successfully")
        except Exception as e:
            logger.error(f"Error loading ML model: {str(e)}")
            raise
    
    return _model, _preprocessor, _label_encoders


def predict_attrition(form_data):
    """
    Predict employee attrition based on form data
    
    Args:
        form_data: Dictionary with employee attributes
        
    Returns:
        tuple: (prediction: 'Yes' or 'No', probability: float)
    """
    model, preprocessor, label_encoders = load_model()
    
    # Create DataFrame with form data in the correct order
    feature_columns = [
        'age', 'gender', 'department', 'job_role', 'years_at_company',
        'years_in_current_role', 'monthly_income', 'total_working_years',
        'education_level', 'job_satisfaction', 'environment_satisfaction',
        'work_life_balance', 'business_travel', 'distance_from_home', 'over_time'
    ]
    
    # Prepare data dictionary
    data_dict = {
        'age': [int(form_data['age'])],
        'gender': [str(form_data['gender'])],
        'department': [str(form_data['department'])],
        'job_role': [str(form_data['job_role'])],
        'years_at_company': [int(form_data['years_at_company'])],
        'years_in_current_role': [int(form_data['years_in_current_role'])],
        'monthly_income': [int(form_data['monthly_income'])],
        'total_working_years': [int(form_data['total_working_years'])],
        'education_level': [int(form_data['education_level'])],
        'job_satisfaction': [int(form_data['job_satisfaction'])],
        'environment_satisfaction': [int(form_data['environment_satisfaction'])],
        'work_life_balance': [int(form_data['work_life_balance'])],
        'business_travel': [str(form_data['business_travel'])],
        'distance_from_home': [float(form_data['distance_from_home'])],
        'over_time': [str(form_data['over_time'])],
    }
    
    # Create DataFrame with columns in the correct order
    df = pd.DataFrame(data_dict, columns=feature_columns)
    
    # Encode categorical features if encoders are available
    categorical_features = ['gender', 'department', 'job_role', 'business_travel', 'over_time']
    for col in categorical_features:
        if col in label_encoders and col in df.columns:
            try:
                # Handle unseen categories
                unique_values = df[col].unique()
                for val in unique_values:
                    if val not in label_encoders[col].classes_:
                        # Use most common class as fallback
                        df[col] = df[col].replace(val, label_encoders[col].classes_[0])
                df[col] = label_encoders[col].transform(df[col])
            except Exception as e:
                logger.warning(f"Error encoding {col}: {str(e)}")
                # Use simple integer encoding as fallback
                df[col] = pd.Categorical(df[col]).codes
    
    # Ensure columns are in the correct order for preprocessor
    df = df[feature_columns]
    
    # Preprocess the features
    try:
        features_processed = preprocessor.transform(df)
    except Exception as e:
        logger.error(f"Error in preprocessing: {str(e)}")
        raise
    
    # Get prediction
    try:
        prediction = model.predict(features_processed)[0]
        probability = model.predict_proba(features_processed)[0]
    except Exception as e:
        logger.error(f"Error in prediction: {str(e)}")
        raise
    
    # Map prediction to 'Yes'/'No'
    prediction_label = 'Yes' if prediction == 1 else 'No'
    # Probability of attrition (class 1)
    attrition_probability = float(probability[1]) if len(probability) > 1 else float(probability[0])
    
    return prediction_label, attrition_probability


def get_recommendations(prediction, probability, form_data):
    """
    Generate recommendations based on prediction and employee data
    
    Args:
        prediction: 'Yes' or 'No'
        probability: Probability score (0-1)
        form_data: Original form data
        
    Returns:
        list: List of recommendation strings
    """
    recommendations = []
    
    # Convert form data to proper types (form values may come as strings)
    try:
        job_satisfaction = int(form_data.get('job_satisfaction', 3))
        environment_satisfaction = int(form_data.get('environment_satisfaction', 3))
        work_life_balance = int(form_data.get('work_life_balance', 3))
        monthly_income = int(form_data.get('monthly_income', 0))
        years_in_current_role = int(form_data.get('years_in_current_role', 0))
        distance_from_home = float(form_data.get('distance_from_home', 0))
        over_time = str(form_data.get('over_time', 'No'))
    except (ValueError, TypeError) as e:
        logger.warning(f"Error converting form data types: {str(e)}")
        # Use defaults if conversion fails
        job_satisfaction = 3
        environment_satisfaction = 3
        work_life_balance = 3
        monthly_income = 0
        years_in_current_role = 0
        distance_from_home = 0
        over_time = 'No'
    
    if prediction == 'Yes' or probability > 0.5:
        # High attrition risk - provide recommendations
        if job_satisfaction < 3:
            recommendations.append("Improve job satisfaction through better role alignment and recognition.")
        
        if environment_satisfaction < 3:
            recommendations.append("Enhance work environment and office culture.")
        
        if work_life_balance < 3:
            recommendations.append("Review work-life balance policies and workload distribution.")
        
        if over_time == 'Yes':
            recommendations.append("Consider reducing overtime requirements and workload.")
        
        # For rupees, threshold is 50000 (approximately $5000 equivalent)
        if monthly_income < 50000:
            recommendations.append("Review compensation package - consider salary adjustment.")
        
        if years_in_current_role > 5:
            recommendations.append("Consider career development opportunities or promotion.")
        
        if distance_from_home > 10:
            recommendations.append("Explore remote work options or relocation assistance.")
        
        if not recommendations:
            recommendations.append("Schedule one-on-one meeting to understand employee concerns.")
            recommendations.append("Review overall employee engagement and retention strategies.")
    else:
        recommendations.append("Employee shows low attrition risk. Continue current engagement practices.")
    
    return recommendations

