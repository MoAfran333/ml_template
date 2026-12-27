# tests/test_preprocess.py

import pandas as pd
import pytest
from src.data.preprocess import clean_transactions, handle_missing_values

class TestCleanTransactions:
    
    def test_removes_duplicate_rows(self):
        df = pd.DataFrame({
            'customer_id': ['A', 'A', 'B'],
            'amount': [100.0, 100.0, 200.0]
        })
        result = clean_transactions(df)
        assert len(result) == 2
    
    def test_preserves_all_columns(self):
        df = pd.DataFrame({
            'customer_id': ['A', 'B'],
            'amount': [100.0, 200.0],
            'channel': ['web', 'mobile']
        })
        result = clean_transactions(df)
        assert set(result.columns) == set(df.columns)
    
    def test_handles_empty_dataframe(self):
        df = pd.DataFrame()
        result = clean_transactions(df)
        assert len(result) == 0

class TestHandleMissingValues:
    
    def test_fills_numeric_with_median(self):
        df = pd.DataFrame({'amount': [100.0, None, 300.0]})
        result = handle_missing_values(df)
        assert result['amount'].isnull().sum() == 0
        assert result['amount'].iloc[1] == 200.0  # Median of 100, 300
