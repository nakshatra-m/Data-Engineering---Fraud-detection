#!/usr/bin/env python3
"""
Quick Start Guide - Fraud Detection Pipeline
Run this to understand the project in 5 minutes
"""

import os
import sys
from pathlib import Path

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def main():
    project_root = Path(__file__).parent
    
    print("\n")
    print("╔══════════════════════════════════════════════════════════════════════╗")
    print("║        FRAUD DETECTION PIPELINE - QUICK START GUIDE                  ║")
    print("╚══════════════════════════════════════════════════════════════════════╝")
    
    # 1. Project Overview
    print_section("📊 PROJECT OVERVIEW")
    print("""
This project demonstrates a complete data engineering pipeline:
  • Input: 10,000 credit card transactions
  • Goal: Detect fraudulent transactions using ML
  • Output: Fraud predictions with confidence scores
  
Key Statistics:
  ✓ 2% fraud rate (class imbalance)
  ✓ 10 raw features → 18 engineered features
  ✓ ~95% ROC-AUC score (typical)
  ✓ Random Forest classifier with 100 trees
""")
    
    # 2. Project Structure
    print_section("📁 PROJECT STRUCTURE")
    print("""
fraud-detection-pipeline/
├── src/                    ← Core modules
│   ├── data_loader.py      (CSV loading & validation)
│   ├── preprocessor.py     (Data cleaning)
│   ├── feature_engineer.py (Feature creation)
│   ├── analyzer.py         (EDA & patterns)
│   ├── model.py            (ML model)
│   ├── prediction_api.py   (Prediction interface)
│   └── logger.py           (Logging)
├── config/config.py        ← Configuration
├── data/
│   └── credit_card_fraud_10k.csv (Raw data)
├── main.py                 ← Run this first!
├── examples.py             ← Usage examples
├── tests.py                ← Unit tests
└── README.md               ← Full documentation
""")
    
    # 3. Installation
    print_section("🔧 INSTALLATION")
    print("""
Step 1: Create virtual environment
  $ python -m venv venv
  $ venv\\Scripts\\activate        (Windows)
  $ source venv/bin/activate      (Mac/Linux)

Step 2: Install dependencies
  $ pip install -r requirements.txt

Dependencies:
  • pandas      - Data manipulation
  • numpy       - Numerical computing
  • scikit-learn - Machine learning
  • matplotlib  - Visualization
  • seaborn     - Statistical plots
""")
    
    # 4. Running the Pipeline
    print_section("🚀 RUNNING THE PIPELINE")
    print("""
Execute the complete pipeline:
  $ python main.py

What happens:
  1. Loads 10,000 raw transactions
  2. Validates data structure and quality
  3. Performs exploratory data analysis
  4. Cleans and preprocesses data
  5. Engineers 8 new features
  6. Splits into 80% train, 20% test
  7. Trains Random Forest model
  8. Evaluates on test set
  9. Generates comprehensive report
  10. Saves model and artifacts

Outputs:
  ✓ models/fraud_model.pkl       - Trained model
  ✓ data/processed_data.csv      - Processed data
  ✓ reports/report_*.json        - JSON report
  ✓ logs/pipeline.log            - Execution logs

Runtime: ~30-60 seconds
""")
    
    # 5. Making Predictions
    print_section("🎯 MAKING PREDICTIONS")
    print("""
Method 1: Run examples script
  $ python examples.py
  
  Includes:
  • Single transaction prediction
  • Batch predictions
  • Model interpretation
  • Risk scenario analysis

Method 2: Use in your code
  from src.prediction_api import PredictionAPI
  
  predictor = PredictionAPI("models/fraud_model.pkl")
  
  # Single prediction
  result = predictor.predict_transaction({
      'amount': 500,
      'transaction_hour': 23,
      'device_trust_score': 45,
      # ... other features
  })
  
  # Batch prediction
  results = predictor.predict_batch(df)
""")
    
    # 6. Key Concepts
    print_section("💡 KEY CONCEPTS EXPLAINED")
    print("""
1. CLASS IMBALANCE
   Problem: Only 2% transactions are fraud, 98% are legitimate
   Solution: Use balanced class weights in model
   Impact: Model learns from both classes equally
   
2. FEATURE ENGINEERING
   • amount_log: Log transformation of amount
   • is_night_transaction: Flag for night transactions
   • risk_score: Combined device trust × transaction velocity
   • More features = better predictions (usually)
   
3. PREPROCESSING
   • Remove duplicates: 0.5% removed
   • Handle missing values: Median for numbers, mode for categories
   • Remove outliers: 3×IQR method
   • Scale features: StandardScaler (μ=0, σ=1)
   
4. CROSS-VALIDATION
   • 5-fold CV: Better estimate of model performance
   • Stratified: Maintains fraud ratio in each fold
   • Prevents overfitting: More robust evaluation
   
5. MODEL METRICS
   • ROC-AUC: 0 to 1 (1 = perfect)
   • Precision: % of flagged frauds that are actually fraud
   • Recall: % of actual frauds that we catch
   • F1-Score: Balance between precision and recall
""")
    
    # 7. Expected Output
    print_section("📈 EXPECTED OUTPUT")
    print("""
When you run 'python main.py', you'll see logs like:

2024-03-26 10:15:32 - root - INFO - Loaded 10000 records
2024-03-26 10:15:32 - root - INFO - Data shape: (10000, 10)
2024-03-26 10:15:33 - root - INFO - Class distribution: {0: 9800, 1: 200}
2024-03-26 10:15:33 - root - INFO - Imbalance ratio: 49.00:1
2024-03-26 10:15:34 - root - INFO - Removed 50 duplicate records
2024-03-26 10:15:35 - root - INFO - Preprocessing complete
2024-03-26 10:15:35 - root - INFO - Created amount-based features
2024-03-26 10:15:36 - root - INFO - Total features: 18
2024-03-26 10:15:37 - root - INFO - Model trained with CV AUC: 0.9523
2024-03-26 10:15:38 - root - INFO - ROC AUC: 0.9487, F1: 0.8213, Recall: 0.8123
2024-03-26 10:15:38 - root - INFO - Model saved to models/fraud_model.pkl

Final Report:
  ✓ Model ROC AUC Score: 0.9487
  ✓ Model F1 Score: 0.8213
  ✓ Report saved to: reports/report_20240326_101538.json
""")
    
    # 8. Understanding Results
    print_section("🔍 UNDERSTANDING RESULTS")
    print("""
JSON Report Contents:
{
  "timestamp": "2024-03-26...",
  "data_summary": {
    "raw_shape": [10000, 10],
    "processed_shape": [9950, 18],
    "memory_usage_mb": 1.24
  },
  "class_distribution": {
    "counts": {0: 9800, 1: 200},
    "imbalance_ratio": 49.0
  },
  "fraud_patterns": {
    "amount": {...},
    "transaction_hour": {...},
    ...
  },
  "model_performance": {
    "roc_auc": 0.9487,
    "precision": 0.8889,
    "recall": 0.8123,
    "f1_score": 0.8213,
    "specificity": 0.9877
  },
  "feature_importance": {...}
}

Interpreting Scores:
  • ROC-AUC 0.9487: Excellent discrimination between fraud/legitimate
  • Precision 0.89: 89% of flagged transactions are actually fraud
  • Recall 0.81: We catch 81% of actual fraudulent transactions
  • F1-Score 0.82: Good balance between precision and recall
  • Specificity 0.99: Almost no false alarms for legitimate transactions
""")
    
    # 9. Next Steps
    print_section("🎓 NEXT STEPS")
    print("""
1. Beginner:
   ✓ Run: python main.py
   ✓ Read: README.md
   ✓ Run: python examples.py
   
2. Intermediate:
   ✓ Review src/ module code
   ✓ Run unit tests: python tests.py
   ✓ Check generated reports in reports/
   ✓ Read ARCHITECTURE.md
   
3. Advanced:
   ✓ Modify hyperparameters in config.py
   ✓ Add new features in feature_engineer.py
   ✓ Try different models in model.py
   ✓ Deploy prediction API to production
   ✓ Add monitoring and retraining logic
   ✓ Implement streaming pipeline
   ✓ Create REST API endpoint
""")
    
    # 10. Troubleshooting
    print_section("🔧 TROUBLESHOOTING")
    print("""
Problem: "ImportError: No module named 'pandas'"
Solution: pip install -r requirements.txt

Problem: "FileNotFoundError: credit_card_fraud_10k.csv"
Solution: Check that data/credit_card_fraud_10k.csv exists

Problem: "Model not trained" or other errors
Solution: 
  1. Check logs/pipeline.log for details
  2. Ensure all dependencies installed
  3. Try running in a clean virtual environment
  4. Check data file format (CSV with headers)

Problem: "Taking too long to run"
Solution: 
  • This is normal (model trains 5-fold CV)
  • Should take 30-60 seconds
  • First run may be slower due to imports
""")
    
    # 11. Key Files Guide
    print_section("📖 KEY FILES GUIDE")
    print("""
Start Here:
  • README.md            - User guide and documentation
  • PROJECT_GUIDE.md     - Comprehensive project overview
  
Technical Details:
  • ARCHITECTURE.md      - System design and diagrams
  • config/config.py     - All settings in one place
  
Code:
  • src/data_loader.py      - Loading & validation
  • src/preprocessor.py     - Cleaning & transformation
  • src/feature_engineer.py - Feature creation
  • src/analyzer.py         - Data exploration
  • src/model.py            - ML model
  • src/prediction_api.py   - Make predictions
  
Examples & Tests:
  • examples.py    - Usage examples
  • tests.py       - Unit tests
  
Configuration:
  • requirements.txt - Python dependencies
  • .gitignore      - Git ignore rules
""")
    
    # 12. Learning Resources
    print_section("📚 LEARNING RESOURCES")
    print("""
Recommended Reading Order:
1. This file (quickstart.py)
2. README.md (overview)
3. main.py (pipeline flow)
4. src/*.py (implementation details)
5. ARCHITECTURE.md (system design)
6. PROJECT_GUIDE.md (deep dive)

Key Concepts to Learn:
  • Data preprocessing pipelines
  • Feature engineering techniques
  • Class imbalance handling
  • Model evaluation metrics
  • Cross-validation
  • Logging and error handling
  • Production-ready code practices
  
Related Topics:
  • Scikit-learn machine learning
  • Pandas data manipulation
  • Python object-oriented design
  • Data pipeline orchestration
""")
    
    # 13. Command Reference
    print_section("⌨️  COMMAND REFERENCE")
    print("""
Core Commands:
  python main.py              # Run complete pipeline
  python examples.py          # Run prediction examples
  python tests.py             # Run unit tests
  python -c "import pandas"   # Test installation
  
File Operations:
  cat logs/pipeline.log       # View execution logs
  cat reports/report_*.json   # View generated report
  ls models/                  # Check saved artifacts
  
Activation:
  venv\\Scripts\\activate      # Windows
  source venv/bin/activate    # Mac/Linux
  pip install -r requirements.txt
""")
    
    # Final message
    print_section("✨ YOU'RE READY!")
    print("""
Next Action: Run the pipeline!
  
  $ python main.py

This single command will:
  ✓ Load credit card fraud data
  ✓ Clean and prepare it
  ✓ Engineer new features
  ✓ Train an ML model
  ✓ Evaluate performance
  ✓ Generate a report
  
All in one pipeline execution!

After that:
  • Check reports/ for results
  • Run examples.py for predictions
  • Read README.md for documentation
  • Explore src/ modules for code
  
Happy learning! 🚀
""")
    
    print("\n" + "="*70)
    print("For more details, see README.md or PROJECT_GUIDE.md")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
