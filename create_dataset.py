"""
Create a realistic Employee Attrition dataset
Based on IBM HR Analytics Employee Attrition dataset structure
"""
import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Number of samples
n_samples = 1470  # Similar to IBM dataset size

print("Creating realistic employee attrition dataset...")

# Generate realistic employee data
data = {
    # Personal Information
    'Age': np.random.normal(37, 9, n_samples).astype(int).clip(18, 60),
    
    'Gender': np.random.choice(['Male', 'Female'], n_samples, p=[0.6, 0.4]),
    
    # Department and Job Role
    'Department': np.random.choice(
        ['Sales', 'Research & Development', 'Human Resources'],
        n_samples,
        p=[0.26, 0.65, 0.09]
    ),
    
    'JobRole': np.random.choice([
        'Sales Executive', 'Research Scientist', 'Laboratory Technician',
        'Manufacturing Director', 'Healthcare Representative', 'Manager',
        'Sales Representative', 'Research Director', 'Human Resources'
    ], n_samples, p=[0.20, 0.19, 0.18, 0.08, 0.08, 0.08, 0.08, 0.06, 0.05]),
    
    # Years and Experience
    'YearsAtCompany': np.random.gamma(2, 3, n_samples).astype(int).clip(0, 40),
    'YearsInCurrentRole': np.random.gamma(1.5, 2.5, n_samples).astype(int).clip(0, 18),
    'TotalWorkingYears': np.random.gamma(3, 2.5, n_samples).astype(int).clip(0, 40),
    
    # Income (correlated with job role and experience)
        'MonthlyIncome': np.random.normal(50000, 30000, n_samples).astype(int).clip(15000, 200000),  # In Rupees
    
    # Education and Satisfaction (1-4 scale)
    'Education': np.random.choice([1, 2, 3, 4, 5], n_samples, p=[0.05, 0.10, 0.30, 0.40, 0.15]),
    'JobSatisfaction': np.random.choice([1, 2, 3, 4], n_samples, p=[0.20, 0.20, 0.30, 0.30]),
    'EnvironmentSatisfaction': np.random.choice([1, 2, 3, 4], n_samples, p=[0.20, 0.20, 0.30, 0.30]),
    'WorkLifeBalance': np.random.choice([1, 2, 3, 4], n_samples, p=[0.15, 0.25, 0.35, 0.25]),
    
    # Travel and Location
    'BusinessTravel': np.random.choice(
        ['Non-Travel', 'Travel_Rarely', 'Travel_Frequently'],
        n_samples,
        p=[0.15, 0.70, 0.15]
    ),
    'DistanceFromHome': np.round(np.random.gamma(2, 5, n_samples), 1).clip(1, 29),
    
    # Overtime
    'OverTime': np.random.choice(['Yes', 'No'], n_samples, p=[0.29, 0.71]),
}

df = pd.DataFrame(data)

# Adjust income based on job role and experience
role_income_multipliers = {
    'Research Director': 1.8,
    'Manager': 1.6,
    'Manufacturing Director': 1.5,
    'Healthcare Representative': 1.3,
    'Research Scientist': 1.2,
    'Sales Executive': 1.1,
    'Laboratory Technician': 0.9,
    'Sales Representative': 0.85,
    'Human Resources': 0.8,
}

for role, multiplier in role_income_multipliers.items():
    mask = df['JobRole'] == role
    df.loc[mask, 'MonthlyIncome'] = (df.loc[mask, 'MonthlyIncome'] * multiplier).astype(int)

# Adjust income based on total working years (in rupees)
df['MonthlyIncome'] = (df['MonthlyIncome'] * (1 + df['TotalWorkingYears'] * 0.02)).astype(int).clip(15000, 200000)

# Generate Attrition target variable based on realistic patterns
attrition_prob = (
    # Low satisfaction increases attrition
    (df['JobSatisfaction'] <= 2).astype(int) * 0.25 +
    (df['EnvironmentSatisfaction'] <= 2).astype(int) * 0.20 +
    (df['WorkLifeBalance'] <= 2).astype(int) * 0.15 +
    
    # Overtime increases attrition
    (df['OverTime'] == 'Yes').astype(int) * 0.20 +
    
        # Low income increases attrition (threshold in rupees)
        (df['MonthlyIncome'] < 50000).astype(int) * 0.15 +
    
    # Long distance increases attrition
    (df['DistanceFromHome'] > 10).astype(int) * 0.10 +
    
    # Stagnation (long time in same role) increases attrition
    (df['YearsInCurrentRole'] > 7).astype(int) * 0.10 +
    
    # Frequent travel can increase attrition
    (df['BusinessTravel'] == 'Travel_Frequently').astype(int) * 0.08 +
    
    # Very low or very high age can affect
    ((df['Age'] < 25) | (df['Age'] > 55)).astype(int) * 0.05 +
    
    # Base probability
    0.05
)

# Add some randomness
attrition_prob = np.clip(attrition_prob + np.random.normal(0, 0.05, n_samples), 0, 1)

# Generate binary attrition with more realistic probabilities
# Scale down probabilities to achieve ~16% attrition rate
attrition_prob = attrition_prob * 0.4  # Scale down
attrition_prob = np.clip(attrition_prob, 0, 0.8)  # Cap at 80%

df['Attrition'] = (np.random.random(n_samples) < attrition_prob).map({True: 'Yes', False: 'No'})

# Fine-tune to get ~16% attrition rate
actual_rate = (df['Attrition'] == 'Yes').mean()
target_rate = 0.16

if actual_rate < target_rate - 0.02:
    # If too low, mark more high-risk employees
    high_risk = attrition_prob > 0.25
    additional = int((target_rate - actual_rate) * n_samples)
    if additional > 0 and high_risk.sum() > 0:
        high_risk_indices = df[high_risk].index[:additional]
        df.loc[high_risk_indices, 'Attrition'] = 'Yes'
elif actual_rate > target_rate + 0.02:
    # If too high, mark fewer low-risk employees
    low_risk = attrition_prob < 0.15
    to_remove = int((actual_rate - target_rate) * n_samples)
    if to_remove > 0 and low_risk.sum() > 0:
        low_risk_indices = df[low_risk & (df['Attrition'] == 'Yes')].index[:to_remove]
        df.loc[low_risk_indices, 'Attrition'] = 'No'

# Save to CSV
output_path = 'data/employee_attrition_dataset.csv'
df.to_csv(output_path, index=False)

print(f"\nDataset created successfully!")
print(f"Saved to: {output_path}")
print(f"\nDataset Statistics:")
print(f"Total records: {len(df)}")
print(f"Attrition rate: {(df['Attrition'] == 'Yes').mean():.2%}")
print(f"\nAttrition by Department:")
print(df.groupby('Department')['Attrition'].apply(lambda x: (x == 'Yes').mean()))
print(f"\nAttrition by Overtime:")
print(df.groupby('OverTime')['Attrition'].apply(lambda x: (x == 'Yes').mean()))
print(f"\nFirst few rows:")
print(df.head())
print(f"\nDataset columns: {list(df.columns)}")

