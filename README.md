# Coffee Shop POS System - Setup Guide

## Installation & Setup

### Prerequisites
- Python 3.8+
- MySQL Server (XAMPP includes MySQL)
- Web Browser

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Setup Database
1. Open XAMPP Control Panel
2. Start MySQL
3. Open your browser and go to `http://localhost/phpmyadmin`
4. Create a new database OR run the SQL setup file:
   - Click "SQL" tab in phpMyAdmin
   - Copy and paste the contents of `database/schema.sql`
   - Click "Go" to execute

Alternatively, if you have MySQL command line access:
```bash
mysql -u root < database/schema.sql
```

### Step 3: Configure Database Connection (if needed)
Edit `database/connection.py` if your MySQL credentials are different:
```python
db = mysql.connector.connect(
    host="localhost",      # Your MySQL host
    user="root",           # Your MySQL username
    password="",           # Your MySQL password
    database="coffee_pos"  # Database name
)
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start at `http://127.0.0.1:5000`

## Features

### 1. Dashboard (/)
- Real-time sales statistics
- Today's total sales and order count
- Low stock alerts
- Top selling products
- Quick links to all features

### 2. Point of Sale (/pos)
- Browse products by category
- Add items to cart
- Multiple payment methods (Cash, GCash, Card)
- Real-time inventory management
- Receipt generation

### 3. Inventory Management (/inventory)
- View all products with current stock levels
- Edit stock quantities and prices
- Filter by category or search by name
- Stock status indicators (Critical, Low, Healthy)
- Real-time stock tracking

### 4. Sales Reports (/reports)
- Total revenue calculations
- Order statistics
- Payment method distribution (charts)
- Top selling products analysis
- Recent orders with detailed view
- Export to CSV functionality

## Database Structure

### Tables:
- **products**: Stores product information (name, category, price, stock)
- **orders**: Stores order header information (order_number, total_amount, payment_method)
- **order_items**: Stores individual items within each order

## Default Products

The system comes with 14 default coffee products:
- Coffees: Espresso, Americano, Latte, Cappuccino, Mocha, Macchiato, Flat White
- Pastries: Croissant, Cheesecake, Chocolate Cake, Muffin
- Cold Drinks: Iced Coffee, Iced Latte
- Specialty: Matcha Latte

## API Endpoints

### Products
- `GET /api/products` - Get available products (with stock > 0)
- `GET /api/inventory` - Get all products including out of stock

### Orders
- `POST /api/order` - Create new order
- `GET /api/orders` - Get all orders
- `GET /api/order/<id>` - Get order details with items

### Inventory
- `PUT /api/product/<id>` - Update product stock and price

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL is running in XAMPP
- Check database credentials in `database/connection.py`
- Verify database "coffee_pos" exists

### Products not appearing
- Ensure database/schema.sql was executed
- Check that products table has data

### Orders not saving
- Verify database connection is working
- Check MySQL error logs

## Demo Usage

1. Go to Dashboard to see overview
2. Click "Start New Order" or navigate to /pos
3. Add products to cart
4. Select payment method
5. Click Checkout
6. View generated receipt in the `receipts/` folder
7. Check inventory levels in /inventory
8. View sales reports in /reports

## File Structure
```
Coffee_Shop_POS/
├── app.py                   # Main Flask application
├── requirements.txt         # Python dependencies
├── database/
│   ├── connection.py       # Database connection handler
│   └── schema.sql          # Database schema and sample data
├── receipt/
│   └── receipt.py          # Receipt generation
├── static/
│   ├── css/
│   │   └── style.css       # Global styles
│   └── js/
│       ├── cart.js         # Shopping cart functionality
│       └── pos.js          # POS page logic
├── template/
│   ├── index.html          # Landing/Dashboard page
│   ├── pos.html            # Point of Sale page
│   ├── inventory.html      # Inventory Management
│   ├── reports.html        # Sales Reports
│   └── product.html        # Product management (future)
└── receipts/               # Generated receipt files
```

## Notes
- All times are based on server time
- Receipt files are saved as .txt files in the receipts folder
- Full responsive design for mobile devices
- Uses Chart.js for report visualizations
