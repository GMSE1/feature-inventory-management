from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory inventory storage (simulated database)
inventory = [
    {
        "id": 1,
        "name": "Organic Milk",
        "barcode": "3250392347000",
        "quantity": 50,
        "price": 3.99,
        "category": "Dairy"
    },
    {
        "id": 2,
        "name": "Whole Wheat Bread",
        "barcode": "3017620422003",
        "quantity": 30,
        "price": 2.49,
        "category": "Bakery"
    }
]

# Counter for generating new IDs
next_id = 3

# ==================== ROUTES ====================

@app.route("/", methods=["GET"])
def home():
    """Welcome endpoint"""
    return jsonify({
        "message": "Welcome to the Inventory Management System API",
        "endpoints": {
            "GET /inventory": "Get all inventory items",
            "GET /inventory/<id>": "Get specific item",
            "POST /inventory": "Add new item",
            "PUT /inventory/<id>": "Update item",
            "DELETE /inventory/<id>": "Delete item",
            "GET /products/search": "Search external product database"
        }
    }), 200


@app.route("/inventory", methods=["GET"])
def get_all_inventory():
    """Get all inventory items"""
    return jsonify(inventory), 200


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_inventory_item(item_id):
    """Get a specific inventory item by ID"""
    item = next((item for item in inventory if item["id"] == item_id), None)
    
    if item is None:
        return jsonify({"error": f"Item with id {item_id} not found"}), 404
    
    return jsonify(item), 200


@app.route("/inventory", methods=["POST"])
def add_inventory_item():
    """Add a new inventory item"""
    global next_id
    
    data = request.get_json()
    
    # Validate required fields
    required_fields = ["name", "quantity", "price"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400
    
    # Validate data types
    try:
        quantity = int(data["quantity"])
        price = float(data["price"])
    except (ValueError, TypeError):
        return jsonify({"error": "Quantity must be an integer and price must be a number"}), 400
    
    # Create new item
    new_item = {
        "id": next_id,
        "name": data["name"],
        "barcode": data.get("barcode", ""),
        "quantity": quantity,
        "price": price,
        "category": data.get("category", "General")
    }
    
    inventory.append(new_item)
    next_id += 1
    
    return jsonify(new_item), 201


@app.route("/inventory/<int:item_id>", methods=["PUT"])
def update_inventory_item(item_id):
    """Update an existing inventory item"""
    item = next((item for item in inventory if item["id"] == item_id), None)
    
    if item is None:
        return jsonify({"error": f"Item with id {item_id} not found"}), 404
    
    data = request.get_json()
    
    # Update only provided fields
    if "name" in data:
        item["name"] = data["name"]
    if "barcode" in data:
        item["barcode"] = data["barcode"]
    if "quantity" in data:
        try:
            item["quantity"] = int(data["quantity"])
        except (ValueError, TypeError):
            return jsonify({"error": "Quantity must be an integer"}), 400
    if "price" in data:
        try:
            item["price"] = float(data["price"])
        except (ValueError, TypeError):
            return jsonify({"error": "Price must be a number"}), 400
    if "category" in data:
        item["category"] = data["category"]
    
    return jsonify(item), 200


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory_item(item_id):
    """Delete an inventory item"""
    global inventory
    
    item = next((item for item in inventory if item["id"] == item_id), None)
    
    if item is None:
        return jsonify({"error": f"Item with id {item_id} not found"}), 404
    
    inventory = [item for item in inventory if item["id"] != item_id]
    
    return jsonify({"message": f"Item {item_id} deleted successfully", "deleted_item": item}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)


# Import external API functions
from external_api import search_product_by_barcode, search_product_by_name

@app.route("/products/search", methods=["GET"])
def search_products():
    """
    Search for products using OpenFoodFacts API
    Query parameters:
        - barcode: Search by barcode
        - name: Search by product name
    """
    barcode = request.args.get("barcode")
    name = request.args.get("name")
    
    if not barcode and not name:
        return jsonify({
            "error": "Please provide either 'barcode' or 'name' query parameter"
        }), 400
    
    if barcode:
        result = search_product_by_barcode(barcode)
    else:
        result = search_product_by_name(name)
    
    if result.get("success"):
        return jsonify(result), 200
    else:
        return jsonify(result), 404
