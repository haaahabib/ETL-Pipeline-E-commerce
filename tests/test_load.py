# Import packages/library
from unittest.mock import patch, mock_open
import pytest
import pandas as pd
from utils.load import save_to_csv

@patch("pandas.DataFrame.to_csv")
def test_save_csv(mock_csv):
    """save ke CSV"""
    df = pd.DataFrame({"Data": [1, 2, 3]})
    save_to_csv(df)
    mock_csv.assert_called_once_with("products.csv", index=False)

@patch("pandas.DataFrame.to_csv")
def test_save_error(mock_csv):
    """Error saat save ke CSV"""
    mock_csv.side_effect = PermissionError("No permission")
    df = pd.DataFrame({"Data": [1]})
    result = save_to_csv(df)
    assert result is None