"""
Model Training and Evaluation Module
Handles model training, prediction, and performance evaluation
"""

import pandas as pd
import numpy as np
import logging
import pickle
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import (
    classification_report, confusion_matrix, roc_auc_score, roc_curve,
    precision_recall_curve, f1_score, precision_score, recall_score
)
from typing import Tuple, Dict, Any

logger = logging.getLogger(__name__)


class FraudDetectionModel:
    """Train and evaluate fraud detection model"""

    def __init__(self, random_state: int = 42):
        """Initialize model"""
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=15,
            min_samples_split=10,
            min_samples_leaf=4,
            random_state=random_state,
            n_jobs=-1,
            class_weight='balanced'  # Handle class imbalance
        )
        self.random_state = random_state
        self.is_trained = False

    def train(self, X_train: pd.DataFrame, y_train: pd.Series) -> Dict[str, float]:
        """
        Train the model
        
        Args:
            X_train: Training features
            y_train: Training target
        
        Returns:
            Training metrics
        """
        logger.info("Starting model training")
        self.model.fit(X_train, y_train)
        self.is_trained = True
        
        # Cross-validation scores
        cv_scores = cross_val_score(self.model, X_train, y_train, cv=5, scoring='roc_auc')
        
        metrics = {
            'cv_mean_auc': float(cv_scores.mean()),
            'cv_std_auc': float(cv_scores.std()),
            'training_samples': len(X_train)
        }
        
        logger.info(f"Model trained with CV AUC: {metrics['cv_mean_auc']:.4f} (+/- {metrics['cv_std_auc']:.4f})")
        
        return metrics

    def evaluate(self, X_test: pd.DataFrame, y_test: pd.Series) -> Dict[str, Any]:
        """
        Evaluate model on test set
        
        Args:
            X_test: Test features
            y_test: Test target
        
        Returns:
            Comprehensive evaluation metrics
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        # Predictions
        y_pred = self.model.predict(X_test)
        y_pred_proba = self.model.predict_proba(X_test)[:, 1]
        
        # Metrics
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        f1 = f1_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        tn, fp, fn, tp = cm.ravel()
        
        # Classification report
        class_report = classification_report(y_test, y_pred, output_dict=True)
        
        metrics = {
            'roc_auc': float(roc_auc),
            'f1_score': float(f1),
            'precision': float(precision),
            'recall': float(recall),
            'accuracy': float((tp + tn) / (tp + tn + fp + fn)),
            'specificity': float(tn / (tn + fp)),
            'confusion_matrix': {
                'true_negatives': int(tn),
                'false_positives': int(fp),
                'false_negatives': int(fn),
                'true_positives': int(tp)
            },
            'classification_report': class_report,
            'test_samples': len(X_test)
        }
        
        logger.info(f"Model Evaluation - ROC AUC: {metrics['roc_auc']:.4f}, "
                   f"F1: {metrics['f1_score']:.4f}, Recall: {metrics['recall']:.4f}")
        
        return metrics

    def predict(self, X: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """
        Make predictions
        
        Args:
            X: Feature matrix
        
        Returns:
            Predictions and probabilities
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        predictions = self.model.predict(X)
        probabilities = self.model.predict_proba(X)[:, 1]
        
        return predictions, probabilities

    def get_feature_importance(self) -> pd.DataFrame:
        """Get feature importance rankings"""
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        importances = self.model.feature_importances_
        feature_names = self.model.feature_names_in_
        
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)
        
        logger.info("Feature importance computed")
        return importance_df

    def save(self, filepath: str) -> None:
        """Save model to disk"""
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'wb') as f:
            pickle.dump(self.model, f)
        
        logger.info(f"Model saved to {filepath}")

    def load(self, filepath: str) -> None:
        """Load model from disk"""
        with open(filepath, 'rb') as f:
            self.model = pickle.load(f)
        
        self.is_trained = True
        logger.info(f"Model loaded from {filepath}")
