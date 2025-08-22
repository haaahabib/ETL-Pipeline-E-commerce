# Import packages/library
from unittest.mock import Mock, patch
import pytest
import requests
from utils.extract import scrape_page, scrape_all_pages

@patch("requests.get")
def test_scrape_page(mock_get):
    """Test scraping satu halaman"""
    mock_res = Mock()
    mock_res.content = """
    <div class="collection-card">
        <h3 class="product-title">T-Shirt</h3>
        <div class="price">$20.00</div>
        <p>Rating: ⭐ 4.0 / 5</p>
        <p>3 Colors</p>
        <p>Size: M</p>
        <p>Gender: Men</p>
    </div>
    """
    mock_get.return_value = mock_res

    products, has_next = scrape_page("https://dummy.url")
    assert len(products) == 1
    assert products[0]["Title"] == "T-Shirt"

@patch("requests.get")
def test_pagination(mock_get):
    """pagination (halaman berikutnya)"""
    mock_res = Mock()
    mock_res.content = '''
    <ul class="pager">  <!-- Perbaikan: struktur parent yang valid -->
        <li class="page-item next"><a href="/page2">Next</a></li>
    </ul>
    '''
    mock_get.return_value = mock_res
    _, has_next = scrape_page("https://dummy.url/page1")
    assert has_next is True  # Sebelumnya gagal karena struktur HTML salah

    # Perbaikan untuk halaman yg tidak memiliki tombol next
    mock_res.content = '''
    <ul class="pager">
        <li class="page-item next disabled"></li>
    </ul>
    '''
    _, has_next = scrape_page("https://dummy.url/page2")
    assert has_next is False

@patch("utils.extract.scrape_page")
def test_scrape_all(mock_scrape):
    mock_scrape.side_effect = [
        ([{"Title": "Page1"}], True),
        ([{"Title": "Page2"}], False)
    ]
    results = scrape_all_pages()
    assert len(results) == 2
    assert results[-1]["Title"] == "Page2"
    