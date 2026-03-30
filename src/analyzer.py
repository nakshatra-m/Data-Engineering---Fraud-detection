"""
Exploratory Data Analysis Module
Provides insights into data distributions and patterns
"""

import pandas as pd
import numpy as np
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class DataAnalyzer:
    """Analyze data patterns and distributions"""

    @staticmethod
    def get_class_distribution(df: pd.DataFrame, target_col: str) -> Dict[str, Any]:
        """Analyze target variable distribution"""
        distribution = df[target_col].value_counts()
        percentages = df[target_col].value_counts(normalize=True) * 100
        
        result = {
            'counts': distribution.to_dict(),
            'percentages': percentages.to_dict(),
            'imbalance_ratio': distribution.max() / distribution.min()
        }
        
        logger.info(f"Class distribution: {result['counts']}")
        logger.info(f"Imbalance ratio: {result['imbalance_ratio']:.2f}:1")
        
        return result

    @staticmethod
    def get_numerical_stats(df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """Get statistics for numerical features"""
        stats = df[columns].describe().T
        stats['skewness'] = df[columns].skew()
        stats['kurtosis'] = df[columns].kurtosis()
        
        logger.info("Computed numerical statistics")
        return stats

    @staticmethod
    def get_fraud_patterns(df: pd.DataFrame, target_col: str = 'is_fraud') -> Dict[str, Any]:
        """Identify patterns in fraudulent transactions"""
        
        fraud_df = df[df[target_col] == 1]
        legitimate_df = df[df[target_col] == 0]
        
        patterns = {}
        
        # Amount patterns
        if 'amount' in df.columns:
            patterns['amount'] = {
                'fraud_mean': float(fraud_df['amount'].mean()),
                'legitimate_mean': float(legitimate_df['amount'].mean()),
                'fraud_median': float(fraud_df['amount'].median()),
                'legitimate_median': float(legitimate_df['amount'].median()),
            }
        
        # Time patterns
        if 'transaction_hour' in df.columns:
            patterns['transaction_hour'] = {
                'fraud_preferred_hours': fraud_df['transaction_hour'].value_counts().head(3).index.tolist(),
                'fraud_night_percentage': (fraud_df['transaction_hour'].isin([22, 23, 0, 1, 2, 3, 4, 5]).sum() 
                                          / len(fraud_df) * 100),
            }
        
        # Trust score patterns
        if 'device_trust_score' in df.columns:
            patterns['device_trust'] = {
                'fraud_mean': float(fraud_df['device_trust_score'].mean()),
                'legitimate_mean': float(legitimate_df['device_trust_score'].mean()),
            }
        
        # Foreign transaction patterns
        if 'foreign_transaction' in df.columns:
            patterns['foreign_transactions'] = {
                'fraud_percentage': (fraud_df['foreign_transaction'].sum() / len(fraud_df) * 100),
                'legitimate_percentage': (legitimate_df['foreign_transaction'].sum() / len(legitimate_df) * 100),
            }
        
        # Location mismatch patterns
        if 'location_mismatch' in df.columns:
            patterns['location_mismatch'] = {
                'fraud_percentage': (fraud_df['location_mismatch'].sum() / len(fraud_df) * 100),
                'legitimate_percentage': (legitimate_df['location_mismatch'].sum() / len(legitimate_df) * 100),
            }
        
        logger.info("Identified fraud patterns")
        return patterns

    @staticmethod
    def get_correlation_analysis(df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """Get correlation matrix for features"""
        corr_matrix = df[columns].corr()
        logger.info("Computed correlation matrix")
        return corr_matrix
