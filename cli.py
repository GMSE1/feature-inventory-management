import click
import requests
import json

# Base URL for the Flask API
BASE_URL = "http://127.0.0.1:5000"

@click.group()
def cli():
    """Inventory Management System CLI"""
    pass


@cli.command()
def list():
    """List all inventory items"""
    try:
        response = requests.get(f"{BASE_URL}/inventory")
        if response.status_code == 200:
            items = response.json()
            if items:
                click.echo("\n" + "="*80)
                click.echo("INVENTORY LIST")
                click.echo("="*80)
                for item in items:
                    click.echo(f"\nID: {item['id']}")
                    click.echo(f"Name: {item['name']}")
                    click.echo(f"Barcode: {item.get('barcode', 'N/A')}")
                    click.echo(f"Quantity: {item['quantity']}")
                    click.echo(f"Price: ${item['price']:.2f}")
                    click.echo(f"Category: {item.get('category', 'N/A')}")
                    click.echo("-" * 40)
            else:
                click.echo("No items in inventory.")
        else:
            click.echo(f"Error: {response.status_code}", err=True)
    except requests.exceptions.RequestException as e:
        click.echo(f"Error connecting to API: {e}", err=True)


@cli.command()
@click.argument('item_id', type=int)
def get(item_id):
    """Get a specific inventory item by ID"""
    try:
        response = requests.get(f"{BASE_URL}/inventory/{item_id}")
        if response.status_code == 200:
            item = response.json()
            click.echo("\n" + "="*80)
            click.echo(f"ITEM DETAILS (ID: {item_id})")
            click.echo("="*80)
            click.echo(f"Name: {item['name']}")
            click.echo(f"Barcode: {item.get('barcode', 'N/A')}")
            click.echo(f"Quantity: {item['quantity']}")
            click.echo(f"Price: ${item['price']:.2f}")
            click.echo(f"Category: {item.get('category', 'N/A')}")
        elif response.status_code == 404:
            click.echo(f"Item with ID {item_id} not found.", err=True)
        else:
            click.echo(f"Error: {response.status_code}", err=True)
    except requests.exceptions.RequestException as e:
        click.echo(f"Error connecting to API: {e}", err=True)


@cli.command()
@click.option('--name', prompt='Product name', help='Name of the product')
@click.option('--quantity', prompt='Quantity', type=int, help='Quantity in stock')
@click.option('--price', prompt='Price', type=float, help='Price per unit')
@click.option('--barcode', default='', help='Product barcode')
@click.option('--category', default='General', help='Product category')
def add(name, quantity, price, barcode, category):
    """Add a new inventory item"""
    try:
        data = {
            "name": name,
            "quantity": quantity,
            "price": price,
            "barcode": barcode,
            "category": category
        }
        
        response = requests.post(
            f"{BASE_URL}/inventory",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            item = response.json()
            click.echo("\n✅ Item added successfully!")
            click.echo(f"ID: {item['id']}")
            click.echo(f"Name: {item['name']}")
            click.echo(f"Quantity: {item['quantity']}")
            click.echo(f"Price: ${item['price']:.2f}")
        else:
            click.echo(f"Error: {response.json().get('error', 'Unknown error')}", err=True)
    except requests.exceptions.RequestException as e:
        click.echo(f"Error connecting to API: {e}", err=True)


@cli.command()
@click.argument('item_id', type=int)
@click.option('--name', help='New product name')
@click.option('--quantity', type=int, help='New quantity')
@click.option('--price', type=float, help='New price')
@click.option('--barcode', help='New barcode')
@click.option('--category', help='New category')
def update(item_id, name, quantity, price, barcode, category):
    """Update an existing inventory item"""
    try:
        # Build update data with only provided fields
        data = {}
        if name:
            data['name'] = name
        if quantity is not None:
            data['quantity'] = quantity
        if price is not None:
            data['price'] = price
        if barcode:
            data['barcode'] = barcode
        if category:
            data['category'] = category
        
        if not data:
            click.echo("No fields provided to update.", err=True)
            return
        
        response = requests.put(
            f"{BASE_URL}/inventory/{item_id}",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            item = response.json()
            click.echo("\n✅ Item updated successfully!")
            click.echo(f"ID: {item['id']}")
            click.echo(f"Name: {item['name']}")
            click.echo(f"Quantity: {item['quantity']}")
            click.echo(f"Price: ${item['price']:.2f}")
        elif response.status_code == 404:
            click.echo(f"Item with ID {item_id} not found.", err=True)
        else:
            click.echo(f"Error: {response.json().get('error', 'Unknown error')}", err=True)
    except requests.exceptions.RequestException as e:
        click.echo(f"Error connecting to API: {e}", err=True)


@cli.command()
@click.argument('item_id', type=int)
@click.confirmation_option(prompt='Are you sure you want to delete this item?')
def delete(item_id):
    """Delete an inventory item"""
    try:
        response = requests.delete(f"{BASE_URL}/inventory/{item_id}")
        
        if response.status_code == 200:
            result = response.json()
            click.echo(f"\n✅ {result['message']}")
        elif response.status_code == 404:
            click.echo(f"Item with ID {item_id} not found.", err=True)
        else:
            click.echo(f"Error: {response.status_code}", err=True)
    except requests.exceptions.RequestException as e:
        click.echo(f"Error connecting to API: {e}", err=True)


@cli.command()
@click.option('--barcode', help='Search by barcode')
@click.option('--name', help='Search by product name')
def search(barcode, name):
    """Search external product database (OpenFoodFacts)"""
    if not barcode and not name:
        click.echo("Please provide either --barcode or --name", err=True)
        return
    
    try:
        params = {}
        if barcode:
            params['barcode'] = barcode
        else:
            params['name'] = name
        
        response = requests.get(f"{BASE_URL}/products/search", params=params)
        
        if response.status_code == 200:
            result = response.json()
            
            if 'product' in result:
                # Single product result (barcode search)
                product = result['product']
                click.echo("\n" + "="*80)
                click.echo("PRODUCT FOUND")
                click.echo("="*80)
                click.echo(f"Name: {product['name']}")
                click.echo(f"Barcode: {product['barcode']}")
                click.echo(f"Brands: {product.get('brands', 'N/A')}")
                click.echo(f"Categories: {product.get('categories', 'N/A')}")
                click.echo(f"Quantity: {product.get('quantity', 'N/A')}")
            elif 'products' in result:
                # Multiple products result (name search)
                products = result['products']
                click.echo(f"\n Found {result['count']} products:")
                click.echo("="*80)
                for i, product in enumerate(products, 1):
                    click.echo(f"\n{i}. {product['name']}")
                    click.echo(f"   Barcode: {product['barcode']}")
                    click.echo(f"   Brands: {product.get('brands', 'N/A')}")
                    click.echo(f"   Categories: {product.get('categories', 'N/A')}")
        elif response.status_code == 404:
            click.echo("No products found.", err=True)
        else:
            click.echo(f"Error: {response.status_code}", err=True)
    except requests.exceptions.RequestException as e:
        click.echo(f"Error connecting to API: {e}", err=True)


if __name__ == '__main__':
    cli()
