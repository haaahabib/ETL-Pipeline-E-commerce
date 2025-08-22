import pandas as pd
from typing import Optional
import gspread
from google.oauth2.service_account import Credentials

# PostgreSQL
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

def save_to_csv(df: pd.DataFrame, filename: str = "products.csv") -> Optional[str]:
    """
    save DF (Data Frame) ke CSV
    Return:
        - None jika error
        - Path file jika sukses
    """
    try:
        df.to_csv(filename, index=False)
        print(f"Data berhasil disimpan di {filename}")
        return filename
    except PermissionError:
        print("Error: permission")
        return None
    except Exception as e:
        print(f"Error menyimpan CSV: {e}")
        return None

# Fungsi Google Sheets (opsional si)
def save_to_google_sheets(
    df: pd.DataFrame,
    spreadsheet_id: str = "1OBlZoLdj5CD5l9sTXsYuXyBUK43WpW_nkSfcpiptfjI",  # ID spreadsheet saya kak
    sheet_name: str = "Products",
    creds_path: str = "google-sheets-api.json"
) -> Optional[str]:
    """
    Simpan data ke Google Sheets
    """
    try:
        # autentikasi
        scopes = ['https://www.googleapis.com/auth/spreadsheets']
        creds = Credentials.from_service_account_file(creds_path, scopes=scopes)
        gc = gspread.authorize(creds)
        
        # open spreadsheet
        spreadsheet = gc.open_by_key(spreadsheet_id)
        
        # ngecek aja apakah sheet ada atau tidak
        # jika ngga ada, bikin sheet baru
        try:
            worksheet = spreadsheet.worksheet(sheet_name)
        except:
            worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=100, cols=20)
        
        # update data
        worksheet.clear()
        worksheet.update(
            [df.columns.values.tolist()] + df.values.tolist(),
            value_input_option='USER_ENTERED'
        )
        
        return f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"
    except Exception as e:
        print(f"Google Sheet error nih: {e}")
        return None

# untuk menyimpan ke PostgreSQL
def save_to_postgres(
    df: pd.DataFrame,
    db_user: str = "postgres",
    db_password: str = "12345",  # Password db
    db_host: str = "localhost",
    db_port: str = "5432",
    db_name: str = "fashion_product",  # nama db
    table_name: str = "fashion_product"  # nama tabel
) -> Optional[str]:
   
    try:
        # url koneksi
        db_url = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
        
        # connect ke DB
        engine = create_engine(db_url)
        
        # save data ke tabel
        with engine.connect() as conn:
            df.to_sql(
                name=table_name,
                con=conn,
                if_exists='replace',  # Ganti data lama
                index=False
            )
        
        return "Data kesimpen di PostgreSQL!"
    
    except SQLAlchemyError as e:
        print(f"Error database: {e}")
        return None
