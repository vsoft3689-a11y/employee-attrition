from django.db import models
from django.utils import timezone


class PredictionHistory(models.Model):
    """Store prediction history for analytics"""
    employee_id = models.CharField(max_length=50, blank=True, null=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    department = models.CharField(max_length=50)
    job_role = models.CharField(max_length=50)
    years_at_company = models.IntegerField()
    years_in_current_role = models.IntegerField()
    monthly_income = models.IntegerField()
    total_working_years = models.IntegerField()
    education_level = models.IntegerField()
    job_satisfaction = models.IntegerField()
    environment_satisfaction = models.IntegerField()
    work_life_balance = models.IntegerField()
    business_travel = models.CharField(max_length=20)
    distance_from_home = models.FloatField()
    over_time = models.CharField(max_length=3)
    
    # Prediction results
    predicted_attrition = models.CharField(max_length=10)  # 'Yes' or 'No'
    probability = models.FloatField()
    
    # Metadata
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Prediction Histories'
    
    def __str__(self):
        return f"Prediction for {self.employee_id or 'Unknown'} - {self.predicted_attrition} ({self.created_at})"

