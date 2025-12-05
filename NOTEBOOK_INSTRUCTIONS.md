# Jupyter Notebook Instructions

## Running the Training Notebook

### 1. Install Jupyter (if not already installed)

```bash
pip install jupyter ipykernel
```

Or install all requirements:
```bash
pip install -r requirements.txt
```

### 2. Start Jupyter Notebook

```bash
jupyter notebook
```

This will open Jupyter in your web browser.

### 3. Open the Notebook

1. Navigate to `train_attrition_model.ipynb` in the Jupyter interface
2. Click on the notebook to open it

### 4. Run the Notebook

You can run the notebook in two ways:

**Option A: Run All Cells**
- Go to `Cell` → `Run All`
- This will execute all cells sequentially

**Option B: Run Cell by Cell**
- Click on a cell and press `Shift + Enter` to run it
- This allows you to see results step by step

### 5. Notebook Sections

The notebook is organized into the following sections:

1. **Import Libraries** - Loads all required packages
2. **Load Dataset** - Reads the employee attrition dataset
3. **Data Exploration** - Visualizations and statistics
4. **Data Preprocessing** - Feature encoding and scaling
5. **Model Training** - Trains Random Forest and Logistic Regression
6. **Model Comparison** - Compares model performance
7. **Visualizations** - Confusion matrices, ROC curves, feature importance
8. **Select Best Model** - Chooses model based on F1-score
9. **Save Model** - Saves the trained model and preprocessing pipeline
10. **Summary** - Training summary

### 6. Expected Output

After running all cells, you should see:
- Data exploration visualizations
- Model performance metrics
- Comparison charts
- Model files saved in the `models/` directory

### 7. Using the Trained Model

Once the notebook completes, the model files will be saved:
- `models/attrition_model.pkl`
- `models/preprocess_pipeline.pkl`
- `models/label_encoders.pkl`

These can be used directly in the Django application.

## Troubleshooting

### Kernel Not Found
If you get a kernel error:
```bash
python -m ipykernel install --user --name=attrition_env
```

### Missing Dependencies
Make sure all packages are installed:
```bash
pip install -r requirements.txt
```

### Dataset Not Found
Ensure the dataset exists at:
```
data/employee_attrition_dataset.csv
```

If not, run:
```bash
python create_dataset.py
```

## Tips

- **Save frequently**: Use `Ctrl + S` to save the notebook
- **Restart kernel**: If something goes wrong, use `Kernel` → `Restart & Clear Output`
- **View outputs**: Scroll through cells to see all visualizations
- **Modify parameters**: You can adjust model parameters in the training section

## Next Steps

After training:
1. Review the model performance metrics
2. Check the visualizations to understand model behavior
3. The model will be automatically saved and ready for use in Django

