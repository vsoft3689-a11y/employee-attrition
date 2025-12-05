# Model Training Summary

## Dataset Information

- **Dataset**: `data/employee_attrition_dataset.csv`
- **Total Records**: 1,470 employees
- **Attrition Rate**: 17.96% (264 employees with attrition, 1,206 without)

### Dataset Statistics

**Attrition by Department:**
- Human Resources: 19.83%
- Research & Development: 16.91%
- Sales: 19.90%

**Attrition by Overtime:**
- No Overtime: 15.50%
- With Overtime: 23.74%

## Model Training Results

### Algorithms Tested

1. **Random Forest Classifier**
   - Parameters: 200 estimators, max_depth=10, balanced_subsample
   - Accuracy: 79.25%
   - Precision: 25.00%
   - Recall: 7.55%
   - F1-Score: 0.1159

2. **Logistic Regression** ⭐ (Selected)
   - Parameters: Balanced class weights, C=1.0, solver='lbfgs'
   - Accuracy: 60.54%
   - Precision: 23.97%
   - Recall: 54.72%
   - F1-Score: 0.3333

### Selected Model

**Logistic Regression** was selected as the best model based on F1-Score (0.3333).

**Why Logistic Regression?**
- Better recall (54.72%) - catches more actual attrition cases
- Better F1-score balance between precision and recall
- More interpretable for business stakeholders
- Handles class imbalance better in this case

### Class Imbalance Handling

- **SMOTE (Synthetic Minority Oversampling Technique)** was applied
- Training data balanced from 965:211 to 965:965
- Helps model learn patterns from minority class better

## Model Files Generated

All model files are saved in the `models/` directory:

1. **attrition_model.pkl** - Trained Logistic Regression model
2. **preprocess_pipeline.pkl** - Preprocessing pipeline (StandardScaler for numerical features)
3. **label_encoders.pkl** - Label encoders for categorical features

## Model Performance Notes

The model shows:
- **Good Recall (54.72%)**: Can identify over half of employees who will leave
- **Moderate Precision (23.97%)**: Some false positives, but acceptable for early warning system
- **Balanced F1-Score (0.33)**: Reasonable trade-off for imbalanced dataset

### Interpretation

- The model is better at **identifying at-risk employees** (high recall)
- Some false positives are acceptable in HR context - better to flag someone who might stay than miss someone who will leave
- The model can be used as an **early warning system** to help HR take proactive retention measures

## Next Steps

1. ✅ Model trained and saved
2. ✅ Ready for use in Django application
3. 🔄 Can be improved with:
   - Feature engineering
   - Hyperparameter tuning
   - Additional algorithms (XGBoost, Gradient Boosting)
   - Cross-validation for more robust evaluation

## Usage

The model is now ready to use in the Django application. Simply:
1. Start the Django server: `python manage.py runserver`
2. Navigate to the Predict page
3. Enter employee details
4. Get attrition predictions with probability scores

---

**Training Date**: December 2, 2025
**Dataset**: 1,470 employee records
**Model**: Logistic Regression with SMOTE

