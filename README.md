# Fraud Detection Pipeline - Data Engineering Project

A production-grade mini data engineering project for credit card fraud detection using machine learning.

## Project Overview

This project demonstrates a complete data engineering pipeline that:
1. **Loads** credit card transaction data
2. **Explores** data patterns and class distributions
3. **Cleans** and preprocesses the data
4. **Engineers** new features for improved predictions
5. **Trains** a Random Forest classifier
6. **Evaluates** model performance with multiple metrics
7. **Generates** comprehensive reports

## Project Structure

```
fraud-detection-pipeline/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── data_loader.py           # Data loading and validation
│   ├── preprocessor.py          # Data cleaning and transformation
│   ├── feature_engineer.py      # Feature creation and selection
│   ├── analyzer.py              # Exploratory data analysis
│   ├── model.py                 # Model training and evaluation
│   └── logger.py                # Logging configuration
├── config/
│   └── config.py                # Configuration and paths
├── data/
│   ├── credit_card_fraud_10k.csv       # Raw data
│   └── processed_data.csv              # Processed data (generated)
├── models/                      # Trained model artifacts
├── reports/                     # Generated reports
├── main.py                      # Main pipeline script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Key Features

### 1. **Data Loading Module** (`data_loader.py`)
- CSV file reading with error handling
- Data structure validation
- Missing value detection
- Duplicate identification
- Memory usage tracking

### 2. **Data Preprocessing** (`preprocessor.py`)
- Duplicate removal
- Missing value imputation (median for numerical, mode for categorical)
- Outlier detection and removal (3×IQR method)
- Categorical encoding (Label Encoding)
- Feature scaling (StandardScaler)

### 3. **Feature Engineering** (`feature_engineer.py`)
- **Amount-based**: log transformation, squared amount, high-amount flag
- **Time-based**: night transactions, business hours indicator
- **Risk scoring**: combines device trust and transaction velocity
- **Interaction features**: high-risk combinations
- **Age segmentation**: binned age groups

### 4. **Exploratory Data Analysis** (`analyzer.py`)
- Class distribution analysis
- Fraud vs. legitimate transaction patterns
- Statistical summaries (skewness, kurtosis)
- Correlation analysis
- Transaction hour and amount patterns

### 5. **Model Training** (`model.py`)
- **Algorithm**: Random Forest Classifier (100 trees)
- **Handling imbalance**: class weights
- **Cross-validation**: 5-fold CV for robustness
- **Evaluation**: AUC, F1, Precision, Recall, Specificity
- **Feature importance**: extraction and ranking

### 6. **Logging System** (`logger.py`)
- Rotating file handler (10MB max, 5 backups)
- Console and file logging
- Timestamp tracking
- Structured error reporting

## Installation

```bash
# Clone or navigate to the project
cd fraud-detection-pipeline

# Create virtual environment (if not already done)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

Run the complete pipeline:

```bash
python main.py
```

### Pipeline Output

The pipeline generates:

1. **Trained Model** (`models/fraud_model.pkl`)
   - Random Forest classifier with 100 estimators
   - Class-balanced weights for imbalanced data

2. **Processed Data** (`data/processed_data.csv`)
   - Cleaned, transformed, and engineered features
   - Ready for downstream analysis

3. **Comprehensive Report** (`reports/report_*.json`)
   - Data summaries and statistics
   - Class distribution and imbalance metrics
   - Fraud patterns identified
   - Model performance metrics
   - Feature importance rankings

4. **Logs** (`logs/pipeline.log`)
   - Detailed execution logs
   - Error tracking and debugging info

## Data Schema

### Input Data Features

| Feature | Type | Description |
|---------|------|-------------|
| transaction_id | int | Unique transaction identifier |
| amount | float | Transaction amount |
| transaction_hour | int | Hour of transaction (0-23) |
| merchant_category | str | Merchant category (e.g., Electronics, Travel) |
| foreign_transaction | binary | 1 if transaction from foreign location |
| location_mismatch | binary | 1 if location doesn't match cardholder |
| device_trust_score | int | Trust score for device (0-100) |
| velocity_last_24h | int | Number of transactions in last 24 hours |
| cardholder_age | int | Age of cardholder |
| is_fraud | binary | Target variable (1=fraud, 0=legitimate) |

## Model Performance Metrics

The model is evaluated using:

- **ROC-AUC**: Area under the Receiver Operating Characteristic curve
- **Precision**: True positives / (True positives + False positives)
- **Recall**: True positives / (True positives + False negatives)
- **F1-Score**: Harmonic mean of precision and recall
- **Specificity**: True negatives / (True negatives + False positives)
- **Confusion Matrix**: TP, TN, FP, FN breakdown

## Preprocessing Pipeline

```
Raw Data
  ↓
[1] Remove Duplicates
  ↓
[2] Handle Missing Values
  ↓
[3] Remove Outliers (3×IQR)
  ↓
[4] Encode Categorical Variables
  ↓
[5] Scale Numerical Features
  ↓
[6] Engineer New Features
  ↓
Clean, Feature-Rich Data
```

## Fraud Detection Patterns

The analysis reveals:

1. **Amount**: Fraudulent transactions differ in average amount
2. **Time**: Night-time transactions show higher fraud rates
3. **Trust Score**: Lower device trust scores correlate with fraud
4. **Velocity**: High transaction velocity increases fraud likelihood
5. **Location**: Mismatched locations + foreign transactions = high risk

## Best Practices Implemented

✅ **Modular Architecture**: Separate concerns into focused modules  
✅ **Comprehensive Logging**: Debug and monitor pipeline execution  
✅ **Error Handling**: Graceful failure with informative messages  
✅ **Data Validation**: Verify data quality before processing  
✅ **Configuration Management**: Centralized settings in config.py  
✅ **Class Imbalance Handling**: Balanced class weights in model  
✅ **Cross-Validation**: Robust model evaluation with 5-fold CV  
✅ **Feature Importance**: Identify valuable predictive features  
✅ **Reproducibility**: Fixed random states for consistent results  
✅ **Report Generation**: JSON reports for downstream systems  

## Common Issues and Solutions

**ImportError: No module named 'pandas'**
- Solution: `pip install -r requirements.txt`

**FileNotFoundError: credit_card_fraud_10k.csv**
- Solution: Ensure CSV is in the `data/` directory

**Model not converging**
- Check class imbalance ratio
- Verify feature scaling was applied
- Review data quality metrics

## Next Steps & Enhancements

- [ ] Deploy model as REST API
- [ ] Add SHAP explanations for predictions
- [ ] Implement real-time streaming pipeline
- [ ] Add hyperparameter tuning
- [ ] Create interactive dashboard with Streamlit
- [ ] Add K-Fold cross-validation analysis
- [ ] Implement ensemble methods (XGBoost, LightGBM)
- [ ] Add drift detection for production monitoring

## Technologies Used

- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning
- **matplotlib/seaborn**: Visualization (future)
- **Python 3.9+**: Programming language

## License

MIT License - feel free to use this project for learning and development.

---

**Created**: March 2026  
**Version**: 1.0.0  
**Status**: Production-Ready
