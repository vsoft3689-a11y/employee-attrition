from django import forms


class EmployeeForm(forms.Form):
    """Form for employee input data"""
    
    # Personal Information
    age = forms.IntegerField(
        label='Age',
        min_value=18,
        max_value=100,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter age (18-100)'
        })
    )
    
    gender = forms.ChoiceField(
        label='Gender',
        choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    # Job Information
    department = forms.ChoiceField(
        label='Department',
        choices=[
            ('Sales', 'Sales'),
            ('Research & Development', 'Research & Development'),
            ('Human Resources', 'Human Resources'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    job_role = forms.ChoiceField(
        label='Job Role',
        choices=[
            ('Sales Executive', 'Sales Executive'),
            ('Research Scientist', 'Research Scientist'),
            ('Laboratory Technician', 'Laboratory Technician'),
            ('Manufacturing Director', 'Manufacturing Director'),
            ('Healthcare Representative', 'Healthcare Representative'),
            ('Manager', 'Manager'),
            ('Sales Representative', 'Sales Representative'),
            ('Research Director', 'Research Director'),
            ('Human Resources', 'Human Resources'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    years_at_company = forms.IntegerField(
        label='Years at Company',
        min_value=0,
        max_value=50,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Years'
        })
    )
    
    years_in_current_role = forms.IntegerField(
        label='Years in Current Role',
        min_value=0,
        max_value=50,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Years'
        })
    )
    
    monthly_income = forms.IntegerField(
        label='Monthly Income',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Rupees (₹)'
        })
    )
    
    total_working_years = forms.IntegerField(
        label='Total Working Years',
        min_value=0,
        max_value=50,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Years'
        })
    )
    
    # Education and Satisfaction
    education_level = forms.ChoiceField(
        label='Education Level',
        choices=[
            (1, 'Below College'),
            (2, 'College'),
            (3, 'Bachelor'),
            (4, 'Master'),
            (5, 'Doctor'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    job_satisfaction = forms.ChoiceField(
        label='Job Satisfaction',
        choices=[
            (1, 'Low'),
            (2, 'Medium'),
            (3, 'High'),
            (4, 'Very High'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    environment_satisfaction = forms.ChoiceField(
        label='Environment Satisfaction',
        choices=[
            (1, 'Low'),
            (2, 'Medium'),
            (3, 'High'),
            (4, 'Very High'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    work_life_balance = forms.ChoiceField(
        label='Work-Life Balance',
        choices=[
            (1, 'Poor'),
            (2, 'Average'),
            (3, 'Good'),
            (4, 'Excellent'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    # Additional Information
    business_travel = forms.ChoiceField(
        label='Business Travel',
        choices=[
            ('Non-Travel', 'Non-Travel'),
            ('Travel_Rarely', 'Travel Rarely'),
            ('Travel_Frequently', 'Travel Frequently'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    distance_from_home = forms.FloatField(
        label='Distance from Home (miles)',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Miles',
            'step': '0.1'
        })
    )
    
    over_time = forms.ChoiceField(
        label='Over Time',
        choices=[('Yes', 'Yes'), ('No', 'No')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )

