"""
Example script showing how to use the fraud detection pipeline
"""

import sys
from pathlib import Path

# Add paths
sys.path.insert(0, str(Path(__file__).parent / "src"))
sys.path.insert(0, str(Path(__file__).parent / "config"))

from config import MODEL_PATH, PROCESSED_DATA_PATH
from src.prediction_api import PredictionAPI
import pandas as pd


def example_single_prediction():
    """Example: Predict fraud for a single transaction"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Single Transaction Prediction")
    print("="*60)
    
    # Load the trained model
    predictor = PredictionAPI(MODEL_PATH)
    
    # Example transaction
    transaction = {
        'amount': 500.0,
        'transaction_hour': 23,
        'merchant_category': 'Electronics',
        'foreign_transaction': 1,
        'location_mismatch': 1,
        'device_trust_score': 45,
        'velocity_last_24h': 5,
        'cardholder_age': 35
    }
    
    result = predictor.predict_transaction(transaction)
    
    print(f"\nTransaction Details:")
    for key, value in transaction.items():
        print(f"  {key}: {value}")
    
    print(f"\nPrediction Results:")
    print(f"  Is Fraudulent: {result['is_fraud']}")
    print(f"  Fraud Probability: {result['fraud_probability']:.2%}")
    print(f"  Legitimate Probability: {result['legitimate_probability']:.2%}")


def example_batch_prediction():
    """Example: Predict fraud for multiple transactions"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Batch Transaction Predictions")
    print("="*60)
    
    if not PROCESSED_DATA_PATH.exists():
        print("Processed data not found. Run main.py first to generate it.")
        return
    
    # Load processed data
    df = pd.read_csv(PROCESSED_DATA_PATH)
    
    # Select first 5 transactions for prediction
    X_sample = df.iloc[:5].drop('is_fraud', axis=1, errors='ignore')
    
    # Load predictor and make predictions
    predictor = PredictionAPI(MODEL_PATH)
    results = predictor.predict_batch(X_sample)
    
    print(f"\nProcessing {len(results)} transactions...")
    print("\nResults:")
    print(results.to_string())
    
    # Summary statistics
    fraud_count = (results['prediction'] == 1).sum()
    high_risk_count = (results['fraud_probability'] > 0.7).sum()
    
    print(f"\nSummary:")
    print(f"  Flagged as Fraud: {fraud_count}")
    print(f"  High Risk (>70% probability): {high_risk_count}")


def example_model_interpretation():
    """Example: Understanding model predictions"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Model Interpretation")
    print("="*60)
    
    transaction_scenarios = [
        {
            'name': 'Low Risk Transaction',
            'data': {
                'amount': 50.0,
                'transaction_hour': 14,
                'merchant_category': 'Grocery',
                'foreign_transaction': 0,
                'location_mismatch': 0,
                'device_trust_score': 95,
                'velocity_last_24h': 1,
                'cardholder_age': 45
            }
        },
        {
            'name': 'Medium Risk Transaction',
            'data': {
                'amount': 300.0,
                'transaction_hour': 20,
                'merchant_category': 'Travel',
                'foreign_transaction': 1,
                'location_mismatch': 0,
                'device_trust_score': 60,
                'velocity_last_24h': 3,
                'cardholder_age': 30
            }
        },
        {
            'name': 'High Risk Transaction',
            'data': {
                'amount': 2000.0,
                'transaction_hour': 2,
                'merchant_category': 'Electronics',
                'foreign_transaction': 1,
                'location_mismatch': 1,
                'device_trust_score': 20,
                'velocity_last_24h': 8,
                'cardholder_age': 25
            }
        }
    ]
    
    predictor = PredictionAPI(MODEL_PATH)
    
    for scenario in transaction_scenarios:
        result = predictor.predict_transaction(scenario['data'])
        
        print(f"\n{scenario['name']}:")
        print(f"  Fraud Risk: {result['fraud_probability']:.2%}")
        print(f"  Classification: {'🚨 FRAUD' if result['is_fraud'] else '✓ LEGITIMATE'}")


if __name__ == "__main__":
    try:
        example_single_prediction()
        example_batch_prediction()
        example_model_interpretation()
        
        print("\n" + "="*60)
        print("All examples completed successfully!")
        print("="*60)
    except FileNotFoundError as e:
        print(f"\nError: {e}")
        print("Please run 'python main.py' first to train the model.")
