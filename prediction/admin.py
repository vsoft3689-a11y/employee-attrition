from django.contrib import admin
from .models import PredictionHistory


@admin.register(PredictionHistory)
class PredictionHistoryAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'predicted_attrition', 'probability', 'department', 'job_role', 'created_at']
    list_filter = ['predicted_attrition', 'department', 'created_at']
    search_fields = ['employee_id', 'department', 'job_role']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'

