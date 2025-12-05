# Employee Attrition Prediction System

A web-based application that predicts employee attrition using machine learning. Built with Django, Scikit-learn, and Bootstrap.

## Features

- **Machine Learning Prediction**: Uses trained ML models (Random Forest, Logistic Regression) to predict employee attrition risk
- **Beautiful UI**: Modern, responsive Bootstrap-based interface
- **Actionable Recommendations**: Provides personalized retention recommendations based on predictions
- **Prediction History**: Tracks and displays past predictions for analysis
- **Form Validation**: Client-side and server-side validation for data integrity

## Requirements

- Python 3.8 or higher
- Django 4.2+
- Scikit-learn 1.3+
- Pandas, NumPy, Joblib

## Installation

1. **Clone or download the project**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Train the ML model**:
   ```bash
   python train_model.py
   ```
   
   Or with your own dataset:
   ```bash
   python train_model.py --data path/to/your/dataset.csv
   ```
   
   This will create:
   - `models/attrition_model.pkl` - The trained ML model
   - `models/preprocess_pipeline.pkl` - The preprocessing pipeline
   - `models/label_encoders.pkl` - Label encoders for categorical features

6. **Run database migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

9. **Access the application**:
   - Open your browser and go to: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Usage

### Making a Prediction

1. Navigate to the **Predict** page from the navigation menu
2. Fill in the employee information form with:
   - Personal information (Age, Gender)
   - Job information (Department, Job Role, Years at Company, etc.)
   - Satisfaction metrics (Job Satisfaction, Environment Satisfaction, Work-Life Balance)
   - Additional information (Business Travel, Distance from Home, Overtime)
3. Click **"Predict Attrition"**
4. View the prediction result with:
   - Attrition risk status (Likely to Leave / Likely to Stay)
   - Probability percentage
   - Personalized recommendations

### Viewing History

- Navigate to the **History** page to view past predictions
- Predictions are automatically saved when made

## Dataset Format

If you want to use your own dataset, it should contain the following columns:

- `Age` - Employee age
- `Gender` - Male/Female/Other
- `Department` - Department name
- `JobRole` - Job role/title
- `YearsAtCompany` - Years at company
- `YearsInCurrentRole` - Years in current role
- `MonthlyIncome` - Monthly salary
- `TotalWorkingYears` - Total years of work experience
- `Education` - Education level (1-5)
- `JobSatisfaction` - Job satisfaction (1-4)
- `EnvironmentSatisfaction` - Environment satisfaction (1-4)
- `WorkLifeBalance` - Work-life balance (1-4)
- `BusinessTravel` - Travel frequency
- `DistanceFromHome` - Distance from home in miles
- `OverTime` - Yes/No
- `Attrition` - Target variable (Yes/No)

## Project Structure

```
employeeattrition/
├── attrition_system/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── prediction/                # Main application
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── forms.py              # Django forms
│   ├── ml_model.py           # ML model loading and prediction
│   ├── urls.py               # URL routing
│   └── templates/            # HTML templates
│       └── prediction/
│           ├── base.html
│           ├── home.html
│           ├── predict_form.html
│           ├── result.html
│           └── history.html
├── models/                   # ML model files (generated)
│   ├── attrition_model.pkl
│   ├── preprocess_pipeline.pkl
│   └── label_encoders.pkl
├── static/                   # Static files (CSS, JS)
├── train_model.py           # ML model training script
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Model Training

The training script (`train_model.py`) supports:

- **Multiple Algorithms**: Random Forest, Logistic Regression
- **Automatic Model Selection**: Chooses best model based on F1-score
- **Class Imbalance Handling**: Uses class weights for balanced training
- **Preprocessing Pipeline**: Standard scaling and label encoding
- **Performance Metrics**: Accuracy, Precision, Recall, F1-score

### Training Options

```bash
# Use default sample data
python train_model.py

# Use your own dataset
python train_model.py --data data/employee_data.csv
```

## Configuration

### Model Paths

Model file paths are configured in `attrition_system/settings.py`:

```python
MODEL_DIR = BASE_DIR / 'models'
MODEL_FILE = MODEL_DIR / 'attrition_model.pkl'
PREPROCESSOR_FILE = MODEL_DIR / 'preprocess_pipeline.pkl'
```

### Database

By default, the project uses SQLite. To use PostgreSQL or MySQL, update `DATABASES` in `settings.py`.

## Troubleshooting

### Model File Not Found

If you see "Model file not found" error:
1. Make sure you've run `python train_model.py` first
2. Check that `models/` directory exists and contains the `.pkl` files

### Import Errors

If you encounter import errors:
1. Make sure all dependencies are installed: `pip install -r requirements.txt`
2. Verify your virtual environment is activated

### Database Errors

If you see database-related errors:
1. Run migrations: `python manage.py migrate`
2. Check that `db.sqlite3` file is created

## Future Enhancements

- User authentication and role-based access
- Visual analytics dashboards
- Model explainability (SHAP values)
- Integration with HR systems
- Email notifications for high-risk employees

## License

This project is for educational and demonstration purposes.

## Support

For issues or questions, please refer to the project documentation or contact the development team.

