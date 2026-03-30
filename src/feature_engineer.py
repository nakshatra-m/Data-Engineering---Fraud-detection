"""
Feature Engineering Module
Creates new features to improve model performance
"""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class FeatureEngineer:
    """Create and select features for modeling"""

    @staticmethod
    def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
        """
        Create new engineered features
        
        Args:
            df: Input DataFrame
        
        Returns:
            DataFrame with new features
        """
        df = df.copy()
        
        # 1. Amount-based features
        if 'amount' in df.columns:
            df['amount_log'] = np.log1p(df['amount'])
            df['amount_squared'] = df['amount'] ** 2
            df['is_high_amount'] = (df['amount'] > df['amount'].quantile(0.75)).astype(int)
            logger.info("Created amount-based features")
        
        # 2. Time-based features
        if 'transaction_hour' in df.columns:
            df['is_night_transaction'] = ((df['transaction_hour'] >= 22) | 
                                         (df['transaction_hour'] < 6)).astype(int)
            df['is_business_hours'] = ((df['transaction_hour'] >= 9) & 
                                       (df['transaction_hour'] <= 17)).astype(int)
            logger.info("Created time-based features")
        
        # 3. Risk score based on trust and velocity
        if 'device_trust_score' in df.columns and 'velocity_last_24h' in df.columns:
            df['risk_score'] = (100 - df['device_trust_score']) * df['velocity_last_24h']
            logger.info("Created risk score feature")
        
        # 4. Interaction features
        if 'foreign_transaction' in df.columns and 'location_mismatch' in df.columns:
            df['high_risk_combination'] = ((df['foreign_transaction'] == 1) & 
                                          (df['location_mismatch'] == 1)).astype(int)
            logger.info("Created interaction features")
        
        # 5. Age-based features
        if 'cardholder_age' in df.columns:
            df['age_group'] = pd.cut(df['cardholder_age'], 
                                     bins=[0, 25, 35, 50, 65, 120], 
                                     labels=[1, 2, 3, 4, 5])
            logger.info("Created age-based features")
        
        return df

    @staticmethod
    def get_feature_importance_analysis(X: pd.DataFrame, y: pd.Series) -> dict:
        """
        Analyze feature importance using correlation
        
        Args:
            X: Feature matrix
            y: Target variable
        
        Returns:
            Dictionary with feature statistics
        """
        correlation_with_target = X.corrwith(y).abs().sort_values(ascending=False)
        
        return {
            'correlations': correlation_with_target.to_dict(),
            'top_features': correlation_with_target.head(10).to_dict(),
            'feature_count': len(X.columns)
        }
