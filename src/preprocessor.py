"""
Data Preprocessing Module
Handles cleaning, transformation, and feature engineering
"""

import pandas as pd
import numpy as np
import logging
from sklearn.preprocessing import StandardScaler, LabelEncoder
from typing import Tuple, Dict

logger = logging.getLogger(__name__)


class DataPreprocessor:
    """Clean, transform, and prepare data for modeling"""

    def __init__(self, numerical_features: list, categorical_features: list):
        """
        Initialize preprocessor
        
        Args:
            numerical_features: List of numerical column names
            categorical_features: List of categorical column names
        """
        self.numerical_features = numerical_features
        self.categorical_features = categorical_features
        self.scaler = StandardScaler()
        self.label_encoders = {}

    def remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate records"""
        initial_count = len(df)
        df = df.drop_duplicates(subset=['transaction_id'])
        removed = initial_count - len(df)
        if removed > 0:
            logger.info(f"Removed {removed} duplicate records")
        return df

    def handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values with appropriate strategies"""
        for col in self.numerical_features:
            if col in df.columns and df[col].isnull().sum() > 0:
                median_val = df[col].median()
                df[col].fillna(median_val, inplace=True)
                logger.info(f"Filled {col} nulls with median: {median_val}")

        for col in self.categorical_features:
            if col in df.columns and df[col].isnull().sum() > 0:
                mode_val = df[col].mode()[0]
                df[col].fillna(mode_val, inplace=True)
                logger.info(f"Filled {col} nulls with mode: {mode_val}")

        return df

    def remove_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove outliers using IQR method"""
        initial_count = len(df)
        
        for col in self.numerical_features:
            if col not in df.columns:
                continue
            
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - 3 * IQR  # Using 3*IQR for extreme outliers
            upper_bound = Q3 + 3 * IQR
            
            df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        
        removed = initial_count - len(df)
        if removed > 0:
            logger.info(f"Removed {removed} outlier records")
        
        return df

    def encode_categorical(self, df: pd.DataFrame, fit: bool = True) -> pd.DataFrame:
        """Encode categorical variables"""
        df_encoded = df.copy()
        
        for col in self.categorical_features:
            if col not in df_encoded.columns:
                continue
            
            if fit:
                self.label_encoders[col] = LabelEncoder()
                df_encoded[col] = self.label_encoders[col].fit_transform(df_encoded[col].astype(str))
                logger.info(f"Encoded categorical feature: {col}")
            else:
                if col not in self.label_encoders:
                    raise ValueError(f"Encoder for {col} not found. Run fit=True first.")
                df_encoded[col] = self.label_encoders[col].transform(df_encoded[col].astype(str))
        
        return df_encoded

    def scale_features(self, df: pd.DataFrame, fit: bool = True) -> pd.DataFrame:
        """Scale numerical features"""
        df_scaled = df.copy()
        
        if fit:
            scaled_values = self.scaler.fit_transform(df_scaled[self.numerical_features])
            logger.info("Fit and transformed numerical features")
        else:
            scaled_values = self.scaler.transform(df_scaled[self.numerical_features])
            logger.info("Transformed numerical features")
        
        df_scaled[self.numerical_features] = scaled_values
        return df_scaled

    def preprocess(self, df: pd.DataFrame, fit: bool = True) -> pd.DataFrame:
        """
        Run full preprocessing pipeline
        
        Args:
            df: Input DataFrame
            fit: Whether to fit transformers (True for training data, False for test)
        
        Returns:
            Preprocessed DataFrame
        """
        logger.info("Starting preprocessing pipeline")
        
        df = self.remove_duplicates(df)
        df = self.handle_missing_values(df)
        df = self.remove_outliers(df)
        df = self.encode_categorical(df, fit=fit)
        df = self.scale_features(df, fit=fit)
        
        logger.info("Preprocessing complete")
        return df
