"""
Main Pipeline Script
Orchestrates the entire fraud detection data engineering pipeline
"""

import sys
import logging
from pathlib import Path
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))
sys.path.insert(0, str(Path(__file__).parent / "config"))

from config import *
from logger import setup_logging
from data_loader import DataLoader
from preprocessor import DataPreprocessor
from feature_engineer import FeatureEngineer
from analyzer import DataAnalyzer
from model import FraudDetectionModel
from sklearn.model_selection import train_test_split

# Setup logging
logger = setup_logging("INFO")


def main():
    """Main pipeline execution"""
    
    logger.info("=" * 60)
    logger.info("FRAUD DETECTION PIPELINE STARTED")
    logger.info("=" * 60)
    
    try:
        # ===== STEP 1: DATA LOADING =====
        logger.info("\n[STEP 1] Loading raw data...")
        loader = DataLoader(RAW_DATA_PATH)
        df_raw = loader.load()
        loader.validate()
        summary = loader.get_summary()
        logger.info(f"Data shape: {summary['shape']}")
        logger.info(f"Memory usage: {summary['memory_usage']:.2f} MB")
        
        # ===== STEP 2: EXPLORATORY DATA ANALYSIS =====
        logger.info("\n[STEP 2] Performing exploratory data analysis...")
        analyzer = DataAnalyzer()
        
        class_dist = analyzer.get_class_distribution(df_raw, TARGET)
        logger.info(f"Class distribution - Fraud: {class_dist['counts'][1]}, "
                   f"Legitimate: {class_dist['counts'][0]}")
        logger.info(f"Imbalance ratio: {class_dist['imbalance_ratio']:.2f}:1")
        
        numerical_stats = analyzer.get_numerical_stats(df_raw, NUMERICAL_FEATURES)
        logger.info("Numerical feature statistics computed")
        
        fraud_patterns = analyzer.get_fraud_patterns(df_raw)
        logger.info(f"Fraud patterns identified")
        
        # ===== STEP 3: DATA PREPROCESSING =====
        logger.info("\n[STEP 3] Preprocessing data...")
        preprocessor = DataPreprocessor(NUMERICAL_FEATURES, CATEGORICAL_FEATURES)
        df_processed = preprocessor.preprocess(df_raw, fit=True)
        logger.info(f"Processed data shape: {df_processed.shape}")
        
        # ===== STEP 4: FEATURE ENGINEERING =====
        logger.info("\n[STEP 4] Engineering features...")
        engineer = FeatureEngineer()
        df_features = engineer.engineer_features(df_processed)
        
        # Get feature importance analysis
        X = df_features.drop([TARGET], axis=1)
        y = df_features[TARGET]
        
        feature_importance_stats = engineer.get_feature_importance_analysis(X, y)
        logger.info(f"Total features: {feature_importance_stats['feature_count']}")
        logger.info(f"Top 3 features: {list(feature_importance_stats['top_features'].keys())[:3]}")
        
        # ===== STEP 5: TRAIN-TEST SPLIT =====
        logger.info("\n[STEP 5] Splitting data into train and test sets...")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, 
            test_size=TEST_SIZE, 
            random_state=RANDOM_STATE,
            stratify=y  # Preserve class distribution
        )
        logger.info(f"Train set: {len(X_train)} samples | Test set: {len(X_test)} samples")
        logger.info(f"Train fraud rate: {y_train.sum() / len(y_train) * 100:.2f}%")
        logger.info(f"Test fraud rate: {y_test.sum() / len(y_test) * 100:.2f}%")
        
        # ===== STEP 6: MODEL TRAINING =====
        logger.info("\n[STEP 6] Training fraud detection model...")
        model = FraudDetectionModel(random_state=RANDOM_STATE)
        training_metrics = model.train(X_train, y_train)
        logger.info(f"CV AUC Score: {training_metrics['cv_mean_auc']:.4f}")
        
        # ===== STEP 7: MODEL EVALUATION =====
        logger.info("\n[STEP 7] Evaluating model on test set...")
        eval_metrics = model.evaluate(X_test, y_test)
        
        logger.info(f"ROC AUC: {eval_metrics['roc_auc']:.4f}")
        logger.info(f"Precision: {eval_metrics['precision']:.4f}")
        logger.info(f"Recall: {eval_metrics['recall']:.4f}")
        logger.info(f"F1-Score: {eval_metrics['f1_score']:.4f}")
        logger.info(f"Specificity: {eval_metrics['specificity']:.4f}")
        
        cm = eval_metrics['confusion_matrix']
        logger.info(f"Confusion Matrix - TP: {cm['true_positives']}, "
                   f"TN: {cm['true_negatives']}, "
                   f"FP: {cm['false_positives']}, "
                   f"FN: {cm['false_negatives']}")
        
        # ===== STEP 8: FEATURE IMPORTANCE =====
        logger.info("\n[STEP 8] Analyzing feature importance...")
        feature_importance = model.get_feature_importance()
        logger.info("Top 5 important features:")
        for idx, row in feature_importance.head(5).iterrows():
            logger.info(f"  {row['feature']}: {row['importance']:.4f}")
        
        # ===== STEP 9: SAVE ARTIFACTS =====
        logger.info("\n[STEP 9] Saving model and artifacts...")
        model.save(MODEL_PATH)
        df_features.to_csv(PROCESSED_DATA_PATH, index=False)
        logger.info(f"Processed data saved to {PROCESSED_DATA_PATH}")
        
        # ===== SAVE COMPREHENSIVE REPORT =====
        logger.info("\n[STEP 10] Generating comprehensive report...")
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'data_summary': {
                'raw_shape': summary['shape'],
                'processed_shape': df_features.shape,
                'memory_usage_mb': summary['memory_usage']
            },
            'class_distribution': {
                'counts': class_dist['counts'],
                'imbalance_ratio': class_dist['imbalance_ratio']
            },
            'fraud_patterns': fraud_patterns,
            'train_test_split': {
                'train_samples': len(X_train),
                'test_samples': len(X_test),
                'train_fraud_rate': float(y_train.sum() / len(y_train)),
                'test_fraud_rate': float(y_test.sum() / len(y_test))
            },
            'model_performance': {
                'training_metrics': training_metrics,
                'test_metrics': {
                    'roc_auc': eval_metrics['roc_auc'],
                    'f1_score': eval_metrics['f1_score'],
                    'precision': eval_metrics['precision'],
                    'recall': eval_metrics['recall'],
                    'accuracy': eval_metrics['accuracy'],
                    'specificity': eval_metrics['specificity']
                }
            },
            'feature_importance': feature_importance_stats['top_features'],
            'model_path': str(MODEL_PATH)
        }
        
        report_path = REPORTS_DIR / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Report saved to {report_path}")
        
        # ===== PIPELINE SUMMARY =====
        logger.info("\n" + "=" * 60)
        logger.info("PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 60)
        logger.info(f"Model ROC AUC Score: {eval_metrics['roc_auc']:.4f}")
        logger.info(f"Model F1 Score: {eval_metrics['f1_score']:.4f}")
        logger.info(f"Model saved to: {MODEL_PATH}")
        logger.info(f"Report saved to: {report_path}")
        logger.info("=" * 60)
        
        return True
        
    except Exception as e:
        logger.error(f"Pipeline failed with error: {str(e)}", exc_info=True)
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
