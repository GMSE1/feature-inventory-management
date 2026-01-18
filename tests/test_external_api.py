import sys
import os
import pytest
from unittest.mock import patch, Mock

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from external_api import search_product_by_barcode, search_product_by_name


def test_search_product_by_barcode_success():
    """Test successful barcode search"""
    # Mock the requests.get call
    with patch('external_api.requests.get') as mock_get:
        # Create mock response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "status": 1,
            "product": {
                "product_name": "Nutella",
                "code": "3017620422003",
                "brands": "Ferrero",
                "categories": "Spreads",
                "quantity": "750g",
                "image_url": "http://example.com/image.jpg",
                "ingredients_text": "Sugar, palm oil, hazelnuts..."
            }
        }
        mock_get.return_value = mock_response
        
        # Call function
        result = search_product_by_barcode("3017620422003")
        
        # Assertions
        assert result["success"] is True
        assert "product" in result
        assert result["product"]["name"] == "Nutella"
        assert result["product"]["barcode"] == "3017620422003"


def test_search_product_by_barcode_not_found():
    """Test barcode search when product not found"""
    with patch('external_api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"status": 0}
        mock_get.return_value = mock_response
        
        result = search_product_by_barcode("0000000000000")
        
        assert result["success"] is False
        assert "error" in result


def test_search_product_by_barcode_api_error():
    """Test barcode search when API returns error"""
    with patch('external_api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response
        
        result = search_product_by_barcode("3017620422003")
        
        assert result["success"] is False
        assert "error" in result


def test_search_product_by_barcode_timeout():
    """Test barcode search with timeout"""
    with patch('external_api.requests.get') as mock_get:
        mock_get.side_effect = Exception("Timeout")
        
        result = search_product_by_barcode("3017620422003")
        
        assert result["success"] is False
        assert "error" in result


def test_search_product_by_name_success():
    """Test successful name search"""
    with patch('external_api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "products": [
                {
                    "product_name": "Coca Cola",
                    "code": "5449000000996",
                    "brands": "Coca-Cola",
                    "categories": "Beverages",
                    "image_url": "http://example.com/coke.jpg"
                },
                {
                    "product_name": "Coca Cola Zero",
                    "code": "5449000054227",
                    "brands": "Coca-Cola",
                    "categories": "Beverages",
                    "image_url": "http://example.com/coke-zero.jpg"
                }
            ]
        }
        mock_get.return_value = mock_response
        
        result = search_product_by_name("coca cola")
        
        assert result["success"] is True
        assert result["count"] == 2
        assert "products" in result
        assert len(result["products"]) == 2


def test_search_product_by_name_not_found():
    """Test name search when no products found"""
    with patch('external_api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"products": []}
        mock_get.return_value = mock_response
        
        result = search_product_by_name("nonexistentproduct123456")
        
        assert result["success"] is False
        assert "error" in result


def test_search_product_by_name_api_error():
    """Test name search when API returns error"""
    with patch('external_api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response
        
        result = search_product_by_name("coca cola")
        
        assert result["success"] is False
        assert "error" in result
