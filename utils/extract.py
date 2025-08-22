# Import packages/library
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from typing import List, Dict, Tuple

def scrape_page(url: str) -> Tuple[List[Dict], bool]:
    """
    Scrape product data dari satu halaman website
    Return:
        - List produk dengan format dict
        - Bool untuk cek apakah ada next page
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        products = []
        
        # extract data produk
        for card in soup.select('.collection-card'):
            try:
                title = card.select_one('.product-title').text.strip()
                
                # handle price (harga) yang unavailable
                price_container = card.select_one('.price-container')
                price = price_container.text.strip() if price_container else "Price Unavailable"
                
                # extract rating
                rating_text = card.find('p', string=lambda t: 'Rating' in str(t)).text
                rating = rating_text.split('⭐')[-1].split('/')[0].strip() if '⭐' in rating_text else "Invalid"
                
                # extract metadata
                colors = card.find('p', string=lambda t: 'Colors' in str(t)).text.split()[0]
                size = card.find('p', string=lambda t: 'Size' in str(t)).text.split(': ')[-1]
                gender = card.find('p', string=lambda t: 'Gender' in str(t)).text.split(': ')[-1]
                
                # create dict untuk produk
                products.append({
                    'Title': title,
                    'Price': price,
                    'Rating': rating,
                    'Colors': colors,
                    'Size': size,
                    'Gender': gender,
                    'Timestamp': datetime.now().isoformat()
                })
            except Exception as e:
                print(f"Error parsing product card: {e}")
                continue
        
        # cek paginasi
        next_button = soup.select_one('.pager .page-item.next:not(.disabled)')
        has_next = next_button is not None
        
        return products, has_next
        
    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        return [], False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return [], False

def scrape_all_pages(base_url: str = "https://fashion-studio.dicoding.dev") -> List[Dict]:
    """Scrape semua halaman hingga tidak ada halaman berikutnya"""
    all_products = []
    current_page = 1
    has_next = True
    
    while has_next:
        url = f"{base_url}/page{current_page}" if current_page > 1 else base_url
        print(f"Scraping page {current_page}...")
        
        products, has_next = scrape_page(url)
        all_products.extend(products)
        
        current_page += 1
        if current_page > 100:  # fail-safe untuk mencegah infinite loop
            break
            
    print(f"Total {len(all_products)} products scraped")
    return all_products
