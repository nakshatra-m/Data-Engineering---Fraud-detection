# Fraud Detection Pipeline - Architecture Guide

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    FRAUD DETECTION PIPELINE                     │
└─────────────────────────────────────────────────────────────────┘
                              │
                ┌─────────────┼─────────────┐
                │             │             │
           ┌────▼───┐    ┌────▼───┐   ┌───▼───┐
           │  INPUT │    │ PROCESS│   │OUTPUT │
           └────┬───┘    └────┬───┘   └───┬───┘
                │             │           │
       ┌────────▼──────┐      │       ┌───▼────────┐
       │ CSV Data File │      │       │ Predictions│
       │ (10k records) │      │       └────────────┘
       └─────────────┬─┘      │
                     │        │
              ┌──────▼────────▼──────┐
              │   DATA PIPELINE      │
              └──────┬───────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
   ┌────▼─────┐ ┌───▼────┐ ┌────▼─────┐
   │Load Data │ │Validate│ │ Explore  │
   └──────────┘ └────────┘ └──────────┘
        │
   ┌────▼──────────────────────────────┐
   │   PREPROCESSING PIPELINE           │
   │  ┌──────────────────────────────┐ │
   │  │ 1. Remove Duplicates         │ │
   │  │ 2. Handle Missing Values     │ │
   │  │ 3. Remove Outliers (3×IQR)   │ │
   │  │ 4. Encode Categoricals       │ │
   │  │ 5. Scale Numerical Features  │ │
   │  └──────────────────────────────┘ │
   └────┬──────────────────────────────┘
        │
   ┌────▼──────────────────────────────┐
   │   FEATURE ENGINEERING              │
   │  ┌──────────────────────────────┐ │
   │  │ • Amount-based Features      │ │
   │  │ • Time-based Features        │ │
   │  │ • Risk Scoring               │ │
   │  │ • Interaction Features       │ │
   │  │ • Age Segmentation           │ │
   │  └──────────────────────────────┘ │
   └────┬──────────────────────────────┘
        │
   ┌────▼──────────────────────────────┐
   │   ANALYSIS & SPLITTING             │
   │  ┌──────────────────────────────┐ │
   │  │ • Class Distribution (80:20) │ │
   │  │ • Fraud Patterns             │ │
   │  │ • Train-Test Split (80:20)   │ │
   │  │ • Stratified Sampling        │ │
   │  └──────────────────────────────┘ │
   └────┬──────────────────────────────┘
        │
   ┌────▼──────────────────────────────┐
   │   MODEL TRAINING                   │
   │  ┌──────────────────────────────┐ │
   │  │ Random Forest Classifier     │ │
   │  │ • 100 estimators             │ │
   │  │ • Max depth: 15              │ │
   │  │ • Balanced class weights     │ │
   │  │ • 5-Fold Cross-Validation    │ │
   │  └──────────────────────────────┘ │
   └────┬──────────────────────────────┘
        │
   ┌────▼──────────────────────────────┐
   │   MODEL EVALUATION                 │
   │  ┌──────────────────────────────┐ │
   │  │ • ROC-AUC Score              │ │
   │  │ • Precision & Recall         │ │
   │  │ • F1-Score                   │ │
   │  │ • Confusion Matrix           │ │
   │  │ • Feature Importance         │ │
   │  └──────────────────────────────┘ │
   └────┬──────────────────────────────┘
        │
   ┌────▼──────────────────────────────┐
   │   ARTIFACTS & REPORTING            │
   │  ┌──────────────────────────────┐ │
   │  │ ✓ Trained Model              │ │
   │  │ ✓ Processed Data             │ │
   │  │ ✓ JSON Report                │ │
   │  │ ✓ Execution Logs             │ │
   │  └──────────────────────────────┘ │
   └────────────────────────────────────┘
```

## Data Flow

```
Raw Transaction Data
    │
    ├─> Duplicates → Removed
    │
    ├─> Missing Values → Imputed (median/mode)
    │
    ├─> Outliers → Removed (3×IQR)
    │
    ├─> Categorical → Label Encoded
    │
    ├─> Numerical → StandardScaled
    │
    ├─> New Features → Engineered
    │
    ├─> Features → Split (80% train, 20% test)
    │
    ├─> Training Data → Model Training
    │
    ├─> Test Data → Model Evaluation
    │
    └─> Predictions → Output Report
```

## Module Dependency Graph

```
main.py
  │
  ├─ logger.py ────────────── (Logging)
  │
  ├─ data_loader.py ────────── (Raw Data Input)
  │   └─ config.py
  │
  ├─ analyzer.py ──────────── (EDA & Patterns)
  │   └─ config.py
  │
  ├─ preprocessor.py ──────── (Data Cleaning)
  │   ├─ sklearn.preprocessing
  │   └─ config.py
  │
  ├─ feature_engineer.py ──── (Feature Creation)
  │   └─ numpy, pandas
  │
  ├─ model.py ─────────────── (ML Model)
  │   ├─ sklearn.ensemble
  │   ├─ sklearn.model_selection
  │   └─ sklearn.metrics
  │
  └─ config.py ────────────── (Central Config)
```

## Class Relationships

```
DataLoader
    │
    ├─> load()          → Read CSV
    ├─> validate()      → Check integrity
    └─> get_summary()   → Descriptive stats

DataPreprocessor
    │
    ├─> remove_duplicates()      → Drop duplicates
    ├─> handle_missing_values()  → Imputation
    ├─> remove_outliers()        → IQR-based removal
    ├─> encode_categorical()     → Label encoding
    ├─> scale_features()         → StandardScaler
    └─> preprocess()             → Full pipeline

FeatureEngineer
    │
    ├─> engineer_features()             → Create new features
    └─> get_feature_importance_analysis() → Correlation analysis

DataAnalyzer
    │
    ├─> get_class_distribution()   → Fraud vs. Legitimate
    ├─> get_numerical_stats()      → Descriptive statistics
    ├─> get_fraud_patterns()       → Pattern discovery
    └─> get_correlation_analysis() → Feature correlations

FraudDetectionModel
    │
    ├─> train()              → Fit model + CV
    ├─> evaluate()           → Compute metrics
    ├─> predict()            → Single/batch predictions
    ├─> get_feature_importance() → Feature rankings
    ├─> save()               → Persist to disk
    └─> load()               → Load from disk

PredictionAPI
    │
    ├─> load_artifacts()      → Load model
    ├─> predict_transaction() → Single prediction
    └─> predict_batch()       → Batch predictions
```

## Data Schema Transformations

```
Stage 1: Raw Data
┌─────────────────────────────────────────────┐
│ transaction_id      (int)                   │
│ amount              (float)                 │
│ transaction_hour    (int)                   │
│ merchant_category   (string)                │
│ foreign_transaction (binary)                │
│ location_mismatch   (binary)                │
│ device_trust_score  (int)                   │
│ velocity_last_24h   (int)                   │
│ cardholder_age      (int)                   │
│ is_fraud            (binary) ← TARGET       │
└─────────────────────────────────────────────┘

Stage 2: After Preprocessing
┌─────────────────────────────────────────────┐
│ All numerical features SCALED (μ=0, σ=1)    │
│ Categorical features ENCODED (0,1,2,...)    │
│ No missing values                           │
│ No duplicates                               │
│ Outliers removed                            │
└─────────────────────────────────────────────┘

Stage 3: After Feature Engineering
┌─────────────────────────────────────────────┐
│ Original features (scaled)                  │
│ + amount_log                                │
│ + amount_squared                            │
│ + is_high_amount                            │
│ + is_night_transaction                      │
│ + is_business_hours                         │
│ + risk_score                                │
│ + high_risk_combination                     │
│ + age_group                                 │
│                                             │
│ Total: 18 features (all numerical)          │
└─────────────────────────────────────────────┘

Stage 4: Model Predictions
┌─────────────────────────────────────────────┐
│ prediction: 0 or 1 (class label)            │
│ probability: [0.0-1.0] (fraud risk)         │
│ confidence: [0.0-1.0] (prediction strength) │
└─────────────────────────────────────────────┘
```

## Model Configuration

```
Algorithm: Random Forest Classifier

Hyperparameters:
┌─────────────────────────────────────┐
│ n_estimators: 100                   │
│ max_depth: 15                       │
│ min_samples_split: 10               │
│ min_samples_leaf: 4                 │
│ class_weight: 'balanced'            │
│ n_jobs: -1 (use all CPUs)          │
│ random_state: 42                    │
└─────────────────────────────────────┘

Cross-Validation: 5-fold Stratified

Performance Metrics:
┌──────────────────────────────────────┐
│ Training: CV AUC (mean ± std)        │
│ Testing:  ROC-AUC, Precision, Recall │
│           F1-Score, Specificity      │
│           Confusion Matrix           │
└──────────────────────────────────────┘
```

## File Organization

```
fraud-detection-pipeline/
│
├── src/                          # Core modules
│   ├── __init__.py
│   ├── data_loader.py           # CSV loading & validation
│   ├── preprocessor.py          # Data cleaning
│   ├── feature_engineer.py      # Feature creation
│   ├── analyzer.py              # EDA & analysis
│   ├── model.py                 # Model training/eval
│   ├── prediction_api.py        # Prediction interface
│   └── logger.py                # Logging setup
│
├── config/                       # Configuration
│   └── config.py                # Central config file
│
├── data/                         # Data directory
│   ├── credit_card_fraud_10k.csv → Raw input
│   └── processed_data.csv       → Processed output
│
├── models/                       # Trained artifacts
│   ├── fraud_model.pkl          # Trained model
│   └── scaler.pkl               # Feature scaler
│
├── reports/                      # Generated reports
│   └── report_*.json            # JSON reports
│
├── logs/                         # Execution logs
│   └── pipeline.log             # Main log file
│
├── main.py                       # Main pipeline script
├── examples.py                   # Usage examples
├── tests.py                      # Unit tests
├── requirements.txt              # Dependencies
├── README.md                     # Documentation
├── ARCHITECTURE.md              # This file
└── .gitignore                   # Git ignore rules
```

---

**Key Design Principles:**

1. **Modularity**: Each component has a single responsibility
2. **Configuration Management**: All settings in one place
3. **Logging**: Comprehensive tracking and debugging
4. **Reproducibility**: Fixed random states and versioning
5. **Scalability**: Can handle larger datasets with minimal changes
6. **Error Handling**: Graceful failures with informative messages
7. **Testing**: Unit tests for critical components
8. **Documentation**: Clear code comments and docstrings
