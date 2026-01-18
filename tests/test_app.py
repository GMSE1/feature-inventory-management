import sys
import os
import pytest
import json

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    """Test the home endpoint returns welcome message"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert "message" in data
    assert "welcome" in data["message"].lower()
    assert "endpoints" in data


def test_get_all_inventory(client):
    """Test GET /inventory returns list of items"""
    response = client.get("/inventory")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 2  # Initial sample data
    # Check structure of first item
    assert "id" in data[0]
    assert "name" in data[0]
    assert "quantity" in data[0]
    assert "price" in data[0]


def test_get_inventory_item_success(client):
    """Test GET /inventory/<id> for existing item"""
    response = client.get("/inventory/1")
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert "name" in data
    assert "quantity" in data
    assert "price" in data


def test_get_inventory_item_not_found(client):
    """Test GET /inventory/<id> for non-existent item"""
    response = client.get("/inventory/9999")
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data


def test_add_inventory_item_success(client):
    """Test POST /inventory with valid data"""
    new_item = {
        "name": "Test Product",
        "quantity": 10,
        "price": 5.99,
        "category": "Test"
    }
    response = client.post(
        "/inventory",
        data=json.dumps(new_item),
        content_type="application/json"
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Test Product"
    assert data["quantity"] == 10
    assert data["price"] == 5.99
    assert "id" in data


def test_add_inventory_item_missing_name(client):
    """Test POST /inventory with missing name field"""
    incomplete_item = {
        "quantity": 10,
        "price": 5.99
    }
    response = client.post(
        "/inventory",
        data=json.dumps(incomplete_item),
        content_type="application/json"
    )
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data


def test_add_inventory_item_missing_quantity(client):
    """Test POST /inventory with missing quantity field"""
    incomplete_item = {
        "name": "Test Product",
        "price": 5.99
    }
    response = client.post(
        "/inventory",
        data=json.dumps(incomplete_item),
        content_type="application/json"
    )
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data


def test_add_inventory_item_invalid_quantity(client):
    """Test POST /inventory with invalid quantity type"""
    invalid_item = {
        "name": "Test Product",
        "quantity": "not a number",
        "price": 5.99
    }
    response = client.post(
        "/inventory",
        data=json.dumps(invalid_item),
        content_type="application/json"
    )
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data


def test_update_inventory_item_success(client):
    """Test PUT /inventory/<id> with valid data"""
    update_data = {
        "quantity": 50,
        "price": 4.99
    }
    response = client.put(
        "/inventory/1",
        data=json.dumps(update_data),
        content_type="application/json"
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["quantity"] == 50
    assert data["price"] == 4.99


def test_update_inventory_item_not_found(client):
    """Test PUT /inventory/<id> for non-existent item"""
    update_data = {"quantity": 50}
    response = client.put(
        "/inventory/9999",
        data=json.dumps(update_data),
        content_type="application/json"
    )
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data


def test_update_inventory_item_partial(client):
    """Test PUT /inventory/<id> with partial update"""
    update_data = {"name": "Updated Name"}
    response = client.put(
        "/inventory/1",
        data=json.dumps(update_data),
        content_type="application/json"
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Updated Name"


def test_delete_inventory_item_success(client):
    """Test DELETE /inventory/<id> for existing item"""
    response = client.delete("/inventory/2")
    assert response.status_code == 200
    data = response.get_json()
    assert "message" in data
    assert "deleted_item" in data


def test_delete_inventory_item_not_found(client):
    """Test DELETE /inventory/<id> for non-existent item"""
    response = client.delete("/inventory/9999")
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data


def test_search_products_missing_parameters(client):
    """Test GET /products/search without query parameters"""
    response = client.get("/products/search")
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data
