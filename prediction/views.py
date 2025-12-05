from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EmployeeForm
from .models import PredictionHistory
from .ml_model import predict_attrition, get_recommendations
import logging

logger = logging.getLogger(__name__)


def home(request):
    """Home/Landing page"""
    return render(request, 'prediction/home.html')


def predict_form(request):
    """Display prediction form and handle form submission"""
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            try:
                # Get form data as dictionary
                form_data = form.cleaned_data
                
                # Make prediction
                prediction, probability = predict_attrition(form_data)
                
                # Get recommendations
                recommendations = get_recommendations(prediction, probability, form_data)
                
                # Save to history (optional)
                try:
                    PredictionHistory.objects.create(
                        age=form_data['age'],
                        gender=form_data['gender'],
                        department=form_data['department'],
                        job_role=form_data['job_role'],
                        years_at_company=form_data['years_at_company'],
                        years_in_current_role=form_data['years_in_current_role'],
                        monthly_income=form_data['monthly_income'],
                        total_working_years=form_data['total_working_years'],
                        education_level=form_data['education_level'],
                        job_satisfaction=form_data['job_satisfaction'],
                        environment_satisfaction=form_data['environment_satisfaction'],
                        work_life_balance=form_data['work_life_balance'],
                        business_travel=form_data['business_travel'],
                        distance_from_home=form_data['distance_from_home'],
                        over_time=form_data['over_time'],
                        predicted_attrition=prediction,
                        probability=probability,
                    )
                except Exception as e:
                    logger.warning(f"Failed to save prediction history: {str(e)}")
                
                # Render results page
                context = {
                    'prediction': prediction,
                    'probability': probability,
                    'probability_percent': round(probability * 100, 2),
                    'recommendations': recommendations,
                    'form_data': form_data,
                }
                return render(request, 'prediction/result.html', context)
            except FileNotFoundError as e:
                messages.error(request, f"Model file not found. Please train the model first. Error: {str(e)}")
                logger.error(f"Model file error: {str(e)}")
            except Exception as e:
                messages.error(request, f"An error occurred during prediction: {str(e)}")
                logger.error(f"Prediction error: {str(e)}")
        else:
            messages.error(request, "Please correct the errors in the form.")
    else:
        form = EmployeeForm()
    
    return render(request, 'prediction/predict_form.html', {'form': form})


def history(request):
    """Display prediction history"""
    predictions = PredictionHistory.objects.all()[:50]  # Limit to last 50
    return render(request, 'prediction/history.html', {'predictions': predictions})

