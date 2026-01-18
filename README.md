# Inventory Management System

A full-stack inventory management system built with Flask, featuring CRUD operations, external API integration with OpenFoodFacts, and a command-line interface.

## Features

✅ **REST API** - Full CRUD operations for inventory management  
✅ **External API Integration** - Fetch product data from OpenFoodFacts  
✅ **CLI Interface** - Manage inventory from the command line  
✅ **Comprehensive Testing** - Unit tests for all endpoints and functions  
✅ **Input Validation** - Robust error handling and data validation  

---

## Tech Stack

- **Backend**: Flask, Flask-CORS
- **HTTP Client**: Requests
- **CLI**: Click
- **Testing**: Pytest
- **External API**: OpenFoodFacts API

---

## Installation

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd inventory-management-system
```

### 2. Set Up Environment

**Using Pipenv (Recommended):**
```bash
pipenv install --python 3.12
pipenv shell
```

**Using pip:**
```bash
pip install flask flask-cors requests click pytest
```

---

## Running the Application

### Start the Flask Server
```bash
python app.py
```

The API will be available at `http://127.0.0.1:5000`

---

## API Documentation

### Base URL
```
http://127.0.0.1:5000
```

### Endpoints

#### 1. Home / Welcome
```http
GET /
```

**Response:**
```json
{
  "message": "Welcome to the Inventory Management System API",
  "endpoints": { ... }
}
```

---

#### 2. Get All Inventory Items
```http
GET /inventory
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Organic Milk",
    "barcode": "3250392347000",
    "quantity": 50,
    "price": 3.99,
    "category": "Dairy"
  }
]
```

---

#### 3. Get Specific Item
```http
GET /inventory/<id>
```

**Response (200):**
```json
{
  "id": 1,
  "name": "Organic Milk",
  "barcode": "3250392347000",
  "quantity": 50,
  "price": 3.99,
  "category": "Dairy"
}
```

**Error (404):**
```json
{
  "error": "Item with id 999 not found"
}
```

---

#### 4. Add New Item
```http
POST /inventory
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "Orange Juice",
  "quantity": 20,
  "price": 4.99,
  "barcode": "1234567890",
  "category": "Beverages"
}
```

**Required Fields:** `name`, `quantity`, `price`  
**Optional Fields:** `barcode`, `category`

**Response (201):**
```json
{
  "id": 3,
  "name": "Orange Juice",
  "quantity": 20,
  "price": 4.99,
  "barcode": "1234567890",
  "category": "Beverages"
}
```

---

#### 5. Update Item
```http
PUT /inventory/<id>
Content-Type: application/json
```

**Request Body (partial update allowed):**
```json
{
  "quantity": 100,
  "price": 3.49
}
```

**Response (200):**
```json
{
  "id": 1,
  "name": "Organic Milk",
  "quantity": 100,
  "price": 3.49,
  "barcode": "3250392347000",
  "category": "Dairy"
}
```

---

#### 6. Delete Item
```http
DELETE /inventory/<id>
```

**Response (200):**
```json
{
  "message": "Item 2 deleted successfully",
  "deleted_item": { ... }
}
```

---

#### 7. Search External Product Database
```http
GET /products/search?barcode=<barcode>
GET /products/search?name=<product_name>
```

**Example:**
```bash
GET /products/search?barcode=3017620422003
GET /products/search?name=nutella
```

**Response (Barcode Search):**
```json
{
  "success": true,
  "product": {
    "name": "Nutella",
    "barcode": "3017620422003",
    "brands": "Ferrero",
    "categories": "Spreads",
    "quantity": "750g",
    "image_url": "...",
    "ingredients": "..."
  }
}
```

**Response (Name Search):**
```json
{
  "success": true,
  "count": 3,
  "products": [
    {
      "name": "Nutella",
      "barcode": "3017620422003",
      "brands": "Ferrero",
      "categories": "Spreads",
      "image_url": "..."
    }
  ]
}
```

---

## CLI Usage

The CLI provides a user-friendly interface to interact with the inventory system.

### Available Commands

#### List All Items
```bash
python cli.py list
```

#### Get Specific Item
```bash
python cli.py get <item_id>
```

#### Add New Item
```bash
# Interactive prompts
python cli.py add

# With options
python cli.py add --name "Apple Juice" --quantity 25 --price 3.49 --category "Beverages"
```

#### Update Item
```bash
python cli.py update <item_id> --quantity 100 --price 4.99
```

#### Delete Item
```bash
python cli.py delete <item_id>
```

#### Search External Database
```bash
# Search by barcode
python cli.py search --barcode 3017620422003

# Search by name
python cli.py search --name "coca cola"
```

#### Help
```bash
python cli.py --help
python cli.py <command> --help
```

---

## Testing

Run all tests:
```bash
pytest
```

Run with verbose output:
```bash
pytest -v
```

Run specific test file:
```bash
pytest tests/test_app.py -v
pytest tests/test_external_api.py -v
```

Run with coverage:
```bash
pytest --cov=. --cov-report=html
```

### Test Coverage

- ✅ API Endpoints (CRUD operations)
- ✅ Input validation and error handling
- ✅ External API integration (mocked)
- ✅ Edge cases and error scenarios

---

## Project Structure
```
inventory-management-system/
├── app.py                      # Flask application with API routes
├── external_api.py             # OpenFoodFacts API integration
├── cli.py                      # Command-line interface
├── tests/
│   ├── __init__.py
│   ├── test_app.py            # API endpoint tests
│   └── test_external_api.py   # External API tests
├── Pipfile                     # Pipenv dependencies
├── Pipfile.lock
├── .gitignore
└── README.md
```

---

## Example Workflows

### Workflow 1: Adding a Product from External Database

1. Search for a product:
```bash
python cli.py search --barcode 3017620422003
```

2. Add it to inventory:
```bash
python cli.py add --name "Nutella" --barcode "3017620422003" --quantity 50 --price 5.99 --category "Spreads"
```

3. Verify it was added:
```bash
python cli.py list
```

### Workflow 2: Updating Stock Levels

1. Check current stock:
```bash
python cli.py get 1
```

2. Update quantity:
```bash
python cli.py update 1 --quantity 75
```

3. Verify update:
```bash
python cli.py get 1
```

---

## Error Handling

The API provides clear error messages:

- **400 Bad Request** - Missing required fields or invalid data types
- **404 Not Found** - Item doesn't exist
- **500 Internal Server Error** - Server-side issues

Example error response:
```json
{
  "error": "Missing required field: name"
}
```

---

## External API Integration

The system integrates with the **OpenFoodFacts API** to fetch real product data:

- **Search by Barcode**: Get detailed product information
- **Search by Name**: Find multiple products matching a search term
- **Data Retrieved**: Product names, brands, categories, ingredients, images

---

## Future Enhancements

- [ ] Persistent database (SQLite/PostgreSQL)
- [ ] User authentication and authorization
- [ ] Web-based frontend interface
- [ ] Barcode scanning functionality
- [ ] Export/import inventory data (CSV, Excel)
- [ ] Inventory alerts (low stock notifications)
- [ ] Product image upload/storage
- [ ] Advanced search and filtering

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature-name`)
3. Commit your changes (`git commit -m 'Add feature'`)
4. Push to the branch (`git push origin feature-name`)
5. Open a Pull Request

---

## License

This project is open source and available under the MIT License.

---

## Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ using Flask and Python**
