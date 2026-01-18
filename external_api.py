import requests

# OpenFoodFacts API base URL
OPENFOODFACTS_API = "https://world.openfoodfacts.org/api/v0"

def search_product_by_barcode(barcode):
    """
    Search for a product by barcode using OpenFoodFacts API
    
    Args:
        barcode (str): Product barcode
        
    Returns:
        dict: Product information or error message
    """
    try:
        url = f"{OPENFOODFACTS_API}/product/{barcode}.json"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("status") == 1:  # Product found
                product = data.get("product", {})
                return {
                    "success": True,
                    "product": {
                        "name": product.get("product_name", "Unknown"),
                        "barcode": barcode,
                        "brands": product.get("brands", ""),
                        "categories": product.get("categories", ""),
                        "quantity": product.get("quantity", ""),
                        "image_url": product.get("image_url", ""),
                        "ingredients": product.get("ingredients_text", "")
                    }
                }
            else:
                return {
                    "success": False,
                    "error": "Product not found in OpenFoodFacts database"
                }
        else:
            return {
                "success": False,
                "error": f"API request failed with status code {response.status_code}"
            }
            
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out"
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": f"Request error: {str(e)}"
        }


def search_product_by_name(name):
    """
    Search for products by name using OpenFoodFacts API
    
    Args:
        name (str): Product name to search
        
    Returns:
        dict: List of products or error message
    """
    try:
        url = f"{OPENFOODFACTS_API}/cgi/search.pl"
        params = {
            "search_terms": name,
            "search_simple": 1,
            "action": "process",
            "json": 1,
            "page_size": 5  # Limit to 5 results
        }
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            products = data.get("products", [])
            
            if products:
                results = []
                for product in products:
                    results.append({
                        "name": product.get("product_name", "Unknown"),
                        "barcode": product.get("code", ""),
                        "brands": product.get("brands", ""),
                        "categories": product.get("categories", ""),
                        "image_url": product.get("image_url", "")
                    })
                
                return {
                    "success": True,
                    "count": len(results),
                    "products": results
                }
            else:
                return {
                    "success": False,
                    "error": "No products found"
                }
        else:
            return {
                "success": False,
                "error": f"API request failed with status code {response.status_code}"
            }
            
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out"
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": f"Request error: {str(e)}"
        }
