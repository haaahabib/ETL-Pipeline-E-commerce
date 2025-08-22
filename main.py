from utils.extract import scrape_all_pages
from utils.transform import transform_data
from utils.load import save_to_csv, save_to_google_sheets, save_to_postgres  # untuk PostgreSQL

def main():
    try:
        print("\nStart proses ETL (Extract, Transform, Load)")
        
        # Extract
        print("\nProses extract data")
        print("Mengambil data dari website.")
        raw_data = scrape_all_pages()
        
        # Transform
        print("\nProses transformasi")
        print("Membersihkan dan memproses data.")
        cleaned_data = transform_data(raw_data)
        
        # Load
        print("\nProses load")
        print("Menyimpan data ke CSV.")
        csv_path = save_to_csv(cleaned_data)
        print(f"Berhasil disimpan ke: {csv_path}")
        
        print("\nMenyimpan ke Google Sheets...")
        sheets_url = save_to_google_sheets(cleaned_data)
        if sheets_url:
            print(f"Berhasil! Google Sheets: {sheets_url}")
        else:
            print("Haduh gagal menyimpan ke Google Sheets.")
            
        # postgreSQL
        print("\nMenyimpan ke PostgreSQL.")
        postgres_result = save_to_postgres(cleaned_data)
        if postgres_result:
            print(f"Berhasil! {postgres_result}")
        else:
            print("Yah gagal menyimpan anjay ke PostgreSQL.")
        
        print("\nProses ETL selesai!")
        
    except Exception as e:
        print(f"\nError: {e}")

# Fungsi main
if __name__ == "__main__":
    main()
    