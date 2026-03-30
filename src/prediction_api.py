"""
Prediction API Module
Provides easy interface for making predictions with trained model
"""

import pickle
import pandas as pd
import logging
from pathlib import Path
from typing import Tuple, Dict, Any

logger = logging.getLogger(__name__)


class PredictionAPI:
    """API for making fraud predictions"""

    def __init__(self, model_path: str, scaler_path: str = None):
        """
        Initialize prediction API
        
        Args:
            model_path: Path to trained model file
            scaler_path: Path to scaler object
        """
        self.model_path = Path(model_path)
        self.scaler_path = Path(scaler_path) if scaler_path else None
        self.model = None
        self.scaler = None
        self.load_artifacts()

    def load_artifacts(self):
        """Load model and scaler from disk"""
        try:
            with open(self.model_path, 'rb') as f:
                self.model = pickle.load(f)
            logger.info(f"Model loaded from {self.model_path}")
        except FileNotFoundError:
            logger.error(f"Model file not found: {self.model_path}")
            raise

    def predict_transaction(self, transaction_data: dict) -> Dict[str, Any]:
        """
        Predict fraud probability for a single transaction
        
        Args:
            transaction_data: Dictionary with transaction features
        
        Returns:
            Dictionary with prediction and confidence
        """
        df = pd.DataFrame([transaction_data])
        prediction, probability = self.model.predict(df), self.model.predict_proba(df)
        
        return {
            'prediction': int(prediction[0]),
            'fraud_probability': float(probability[0, 1]),
            'legitimate_probability': float(probability[0, 0]),
            'is_fraud': bool(prediction[0] == 1)
        }

    def predict_batch(self, transactions_df: pd.DataFrame) -> pd.DataFrame:
        """
        Predict fraud for multiple transactions
        
        Args:
            transactions_df: DataFrame with transactions
        
        Returns:
            DataFrame with predictions and probabilities
        """
        predictions = self.model.predict(transactions_df)
        probabilities = self.model.predict_proba(transactions_df)
        
        results = pd.DataFrame({
            'prediction': predictions,
            'fraud_probability': probabilities[:, 1],
            'legitimate_probability': probabilities[:, 0]
        })
        
        return results
