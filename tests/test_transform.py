# Import packages/library
import pytest
import pandas as pd
from utils.transform import transform_data

@pytest.fixture
def raw_data():
    return [
        {
            "Title": "Valid", 
            "Price": "$10.00", 
            "Rating": "4.5", 
            "Colors": "3", 
            "Size": "M", 
            "Gender": "Men",
            "Timestamp": "2024-05-09T00:00:00"  # Kolom wajib
        },
        {
            "Title": "Unknown Product", 
            "Price": "Invalid", 
            "Rating": "NaN", 
            "Colors": "5", 
            "Size": "L", 
            "Gender": "Women",
            "Timestamp": "2024-05-09T00:00:00"  # Kolom wajib
        }
    ]

def test_filter_data(raw_data):
    """Filter data invalid"""
    df = transform_data(raw_data)
    assert len(df) == 1
    assert df.iloc[0]["Title"] == "Valid"

def test_convert_price(raw_data):
    """Konversi Dolar USD ke Rupiah"""
    df = transform_data(raw_data)
    assert df.iloc[0]["Price"] == 10.0 * 16000

def test_remove_duplicates():
    """Hapus duplikat data"""
    data = [
        {
            "Title": "Dupe", 
            "Price": "$10", 
            "Rating": "4", 
            "Colors": "3", 
            "Size": "M", 
            "Gender": "Men",
            "Timestamp": "2024-05-09T00:00:00"  # Timestamp
        },
        {
            "Title": "Dupe", 
            "Price": "$10", 
            "Rating": "4", 
            "Colors": "3", 
            "Size": "M", 
            "Gender": "Men",
            "Timestamp": "2024-05-09T00:00:00"  # duplikat
        }
    ]
    df = transform_data(data)
    assert len(df) == 1  