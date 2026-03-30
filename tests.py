"""
Unit tests for the fraud detection pipeline
"""

import unittest
import pandas as pd
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
sys.path.insert(0, str(Path(__file__).parent / "config"))

from src.preprocessor import DataPreprocessor
from src.feature_engineer import FeatureEngineer
from src.analyzer import DataAnalyzer


class TestPreprocessor(unittest.TestCase):
    """Test data preprocessing functionality"""

    def setUp(self):
        """Setup test data"""
        self.df = pd.DataFrame({
            'amount': [100, 200, 300, np.nan, 500],
            'device_trust_score': [80, 70, 60, 50, 40],
            'velocity_last_24h': [1, 2, 3, 4, 100],  # 100 is outlier
            'merchant_category': ['Food', 'Travel', 'Food', 'Travel', 'Electronics']
        })
        self.preprocessor = DataPreprocessor(
            numerical_features=['amount', 'device_trust_score', 'velocity_last_24h'],
            categorical_features=['merchant_category']
        )

    def test_missing_value_handling(self):
        """Test that missing values are properly filled"""
        df = self.preprocessor.handle_missing_values(self.df)
        self.assertEqual(df['amount'].isnull().sum(), 0)

    def test_outlier_removal(self):
        """Test that outliers are detected and removed"""
        initial_rows = len(self.df)
        df = self.preprocessor.remove_outliers(self.df)
        # Should remove at least one outlier row
        self.assertLess(len(df), initial_rows)

    def test_categorical_encoding(self):
        """Test categorical variable encoding"""
        df = self.preprocessor.encode_categorical(self.df, fit=True)
        self.assertTrue(df['merchant_category'].dtype in [np.int64, np.int32])

    def test_feature_scaling(self):
        """Test that features are properly scaled"""
        df = self.preprocessor.scale_features(self.df, fit=True)
        # Scaled features should have mean close to 0
        for col in self.preprocessor.numerical_features:
            self.assertAlmostEqual(df[col].mean(), 0, places=1)


class TestFeatureEngineering(unittest.TestCase):
    """Test feature engineering functionality"""

    def setUp(self):
        """Setup test data"""
        self.df = pd.DataFrame({
            'amount': [100, 200, 300],
            'transaction_hour': [2, 14, 22],
            'device_trust_score': [90, 50, 30],
            'velocity_last_24h': [1, 3, 8],
            'foreign_transaction': [0, 1, 1],
            'location_mismatch': [0, 0, 1],
            'cardholder_age': [25, 45, 65]
        })

    def test_amount_features_created(self):
        """Test that amount-based features are created"""
        df = FeatureEngineer.engineer_features(self.df)
        self.assertIn('amount_log', df.columns)
        self.assertIn('amount_squared', df.columns)
        self.assertIn('is_high_amount', df.columns)

    def test_time_features_created(self):
        """Test that time-based features are created"""
        df = FeatureEngineer.engineer_features(self.df)
        self.assertIn('is_night_transaction', df.columns)
        self.assertIn('is_business_hours', df.columns)

    def test_feature_count(self):
        """Test that new features are added"""
        original_cols = len(self.df.columns)
        df = FeatureEngineer.engineer_features(self.df)
        new_cols = len(df.columns)
        self.assertGreater(new_cols, original_cols)


class TestDataAnalyzer(unittest.TestCase):
    """Test data analysis functionality"""

    def setUp(self):
        """Setup test data with fraud cases"""
        self.df = pd.DataFrame({
            'amount': [100, 500, 200, 1000],
            'transaction_hour': [14, 23, 10, 2],
            'device_trust_score': [90, 30, 70, 20],
            'is_fraud': [0, 1, 0, 1]
        })

    def test_class_distribution(self):
        """Test class distribution analysis"""
        dist = DataAnalyzer.get_class_distribution(self.df, 'is_fraud')
        self.assertIn('counts', dist)
        self.assertIn('imbalance_ratio', dist)

    def test_numerical_stats(self):
        """Test numerical statistics computation"""
        cols = ['amount', 'transaction_hour']
        stats = DataAnalyzer.get_numerical_stats(self.df, cols)
        self.assertIn('skewness', stats.columns)
        self.assertIn('kurtosis', stats.columns)

    def test_fraud_patterns(self):
        """Test fraud pattern detection"""
        patterns = DataAnalyzer.get_fraud_patterns(self.df)
        self.assertIn('amount', patterns)


if __name__ == '__main__':
    unittest.main()
