# ETL Pipeline untuk Data E-commerce Fashion

Proyek ini adalah implementasi alur kerja ETL (Extract, Transform, Load) end-to-end yang dirancang untuk mengotomatisasi pengumpulan, pembersihan, dan penyimpanan data produk dari situs e-commerce fashion.

---

## Fitur Utama

-   **Extract**: Melakukan *web scraping* secara otomatis dari situs [Fashion Studio Dicoding](https://fashion-studio.dicoding.dev) untuk mengumpulkan katalog produk.
-   **Transform**: Membersihkan dan memproses data mentah. Proses ini mencakup:
    -   Menghapus data yang tidak valid atau tidak lengkap.
    -   Mengonversi harga dari Dolar (USD) ke Rupiah (IDR).
    -   Menstandardisasi tipe data dan menghapus duplikat.
-   **Load**: Menyimpan data yang sudah bersih ke tiga tujuan berbeda:
    1.  File **CSV** lokal.
    2.  **Google Sheets**.
    3.  Database **PostgreSQL**.

---

## Tech Stack

-   **Bahasa**: Python
-   **Library Utama**:
    -   `requests` & `BeautifulSoup4` untuk proses *web scraping*.
    -   `pandas` untuk manipulasi dan pembersihan data.
    -   `gspread` & `google-auth` untuk integrasi dengan Google Sheets.
    -   `SQLAlchemy` & `psycopg2` untuk koneksi ke PostgreSQL.
    -   `pytest` untuk *unit testing*.

---

## Cara Menjalankan Proyek

1.  **Clone Repositori**
    ```bash
    git clone https://github.com/haaahabib/ETL-Pipeline-E-commerce.git
    cd [NAMA_FOLDER_REPOSITORI]
    ```

2.  **Install Dependencies**
    Pastikan Anda memiliki Python 3.x terinstal, lalu jalankan:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Konfigurasi**
    -   **Google Sheets**: Pastikan file `google-sheets-api.json` Anda berada di direktori utama dan sudah dikonfigurasi dengan benar.
    -   **PostgreSQL**: Sesuaikan detail koneksi database (user, password, host, db_name) di dalam file `utils/load.py` jika perlu.

4.  **Jalankan Pipeline ETL**
    ```bash
    python main.py
    ```

5.  **(Opsional) Jalankan Unit Tests**
    ```bash
    pytest
    ```
