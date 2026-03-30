"""
Data Loading Module
Handles reading and initial validation of data
"""

import pandas as pd
import logging
from pathlib import Path
from typing import Tuple

logger = logging.getLogger(__name__)


class DataLoader:
    """Load and validate data from CSV files"""

    def __init__(self, file_path: str):
        """
        Initialize DataLoader
        
        Args:
            file_path: Path to the CSV file
        """
        self.file_path = Path(file_path)
        self.data = None

    def load(self) -> pd.DataFrame:
        """
        Load CSV file into DataFrame
        
        Returns:
            DataFrame with loaded data
        """
        try:
            self.data = pd.read_csv(self.file_path)
            logger.info(f"Loaded {len(self.data)} records from {self.file_path}")
            logger.info(f"Columns: {list(self.data.columns)}")
            return self.data
        except FileNotFoundError:
            logger.error(f"File not found: {self.file_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise

    def validate(self) -> bool:
        """
        Validate data structure and content
        
        Returns:
            True if validation passes
        """
        if self.data is None:
            raise ValueError("Data not loaded. Call load() first.")

        # Check for required columns
        required_cols = {'transaction_id', 'amount', 'is_fraud'}
        missing_cols = required_cols - set(self.data.columns)
        
        if missing_cols:
            logger.error(f"Missing required columns: {missing_cols}")
            return False

        # Check for duplicates
        duplicates = self.data['transaction_id'].duplicated().sum()
        if duplicates > 0:
            logger.warning(f"Found {duplicates} duplicate transaction_ids")

        # Check for null values
        null_counts = self.data.isnull().sum()
        if null_counts.sum() > 0:
            logger.warning(f"Found null values:\n{null_counts[null_counts > 0]}")

        logger.info("Data validation passed")
        return True

    def get_summary(self) -> dict:
        """Get basic data summary"""
        if self.data is None:
            raise ValueError("Data not loaded")
        
        return {
            'shape': self.data.shape,
            'dtypes': self.data.dtypes.to_dict(),
            'null_counts': self.data.isnull().sum().to_dict(),
            'memory_usage': self.data.memory_usage(deep=True).sum() / 1024**2  # MB
        }
