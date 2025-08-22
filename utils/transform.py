import pandas as pd
import numpy as np
from typing import List, Dict

def transform_data(raw_data: List[Dict]) -> pd.DataFrame:
    """transformasi dan data cleaning"""
    df = pd.DataFrame(raw_data)
    
    # 1. filter data invalid (unknown, unavailable, invalid)
    # hapus aja deh produk yang tidak memiliki info penting
    df = df[
        (df['Title'] != "Unknown Product") &
        (df['Price'] != "Price Unavailable") &
        (df['Rating'] != "Invalid")
    ]
    
    # 2. konversi dolar ke rupiah
    df['Price'] = df['Price'].astype(str).str.replace('$', '', regex=False)
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
    df['Price'] = df['Price'] * 16000  # Kurs 16.000
    
    # 3. konversi tipe data
    df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
    df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce')
    
    # 4. clean data
    df['Size'] = df['Size'].astype(str).str.replace('Size: ', '', regex=False)
    df['Gender'] = df['Gender'].astype(str).str.replace('Gender: ', '', regex=False)
    
    # 5. handle missing values dan duplikat
    df.dropna(inplace=True)
    df.drop_duplicates(subset=['Title', 'Price'], keep='first', inplace=True)
    
    # 6. konversi tipe data
    df = df.astype({
        'Title': 'string',
        'Price': 'float64',
        'Rating': 'float64',
        'Colors': 'int64',
        'Size': 'string',
        'Gender': 'string',
        'Timestamp': 'string'
    })
    
    return df.reset_index(drop=True)
