---
title: Coffee Shop POS System - Complete Setup
---

# ☕ Coffee Shop POS System - Complete Setup & User Guide

## ✓ What's Been Created

Your complete web-based Point of Sale system for a coffee shop is now ready with:

### 🏠 **Landing/Dashboard Page** (`/`)
- Modern, professional UI with gradient design
- Real-time sales statistics
- Today's sales total and order count  
- Low stock alerts for inventory management
- Top-selling products display
- Quick navigation to all features

### 💳 **Point of Sale Page** (`/pos`)
- Interactive menu with product categories
  - Coffee, Pastries, Cold Drinks, Specialty
- Add-to-cart functionality
- Shopping cart with real-time updates
- Multiple payment methods (Cash, GCash, Card)
- Automatic receipt generation
- Direct database integration for pricing and stock

### 📦 **Inventory Management** (`/inventory`)
- Complete product listing
- Edit stock quantities and prices directly
- Search functionality by product name
- Filter by category
- Stock status indicators (Critical/Low/Healthy)
- Real-time database synchronization
- Statistics showing total products, low stock items, healthy stock

### 📊 **Sales Reports** (`/reports`)
- Revenue and sales analytics
- Charts and graphs (Chart.js)
  - Payment method distribution
  - Top 5 products sold
- Detailed order history with expandable order items
- Export to CSV functionality
- Print capability for reports
- Real-time data calculations

### 🗄️ **Database**
- MySQL database with 3 main tables:
  - **products**: All menu items with pricing and stock
  - **orders**: Transaction records
  - **order_items**: Line items for each order
- 14 pre-loaded coffee shop products
- Automatic stock management

---

## 🚀 How to Start Using

### 1️⃣ **Prerequisites Check**
✓ Python installed
✓ MySQL running (XAMPP MySQL service)
✓ Flask and mysql-connector-python installed

### 2️⃣ **Start the Application**

```bash
cd c:\xampp\htdocs\Coffee_Shop_POS
python app.py
```

The app is now running at: **http://localhost:5000**

### 3️⃣ **Access the System**

**Landing Page:**
- Go to `http://localhost:5000`
- See dashboard with today's stats

**Make a Sale:**
- Click "Start New Order" or go to `/pos`
- Browse products by category
- Add items to cart
- Select payment method
- Click Checkout
- Receipt auto-generates and displays confirmation number

**Manage Inventory:**
- Go to `/inventory`
- View all products with stock levels
- Click "Edit" to change stock or prices
- Changes save immediately to database

**View Reports:**
- Go to `/reports`
- See sales charts and analytics
- View order history
- Export data to CSV
- Print reports

---

## 📁 Project Structure

```
Coffee_Shop_POS/
├── app.py                      # Main Flask application (all routes & API endpoints)
├── setup_db.py                 # Database initialization script
├── requirements.txt            # Python dependencies
├── README.md                  # Full documentation
│
├── database/
│   ├── connection.py          # MySQL connection handler
│   └── schema.sql             # Database schema & sample data
│
├── receipt/
│   └── receipt.py             # Receipt generation & formatting
│
├── static/
│   ├── css/
│   │   └── style.css          # Global styling (responsive design)
│   └── js/
│       ├── cart.js            # Shopping cart functionality
│       └── pos.js             # POS page logic
│
├── template/
│   ├── index.html             # Landing/Dashboard page
│   ├── pos.html               # Point of Sale interface
│   ├── inventory.html         # Inventory management page
│   └── reports.html           # Sales reports & analytics
│
└── receipts/                  # Auto-generated receipt files
```

---

## 🔌 API Endpoints Reference

All endpoints return JSON and automatically update the database:

### **Product Management**
```
GET  /api/products          → Get available products (stock > 0)
GET  /api/inventory         → Get ALL products (including out of stock)
PUT  /api/product/<id>      → Update product stock/price
```

### **Orders**
```
POST /api/order             → Create new order & deduct from inventory
GET  /api/orders            → Get all orders history
GET  /api/order/<id>        → Get specific order with line items
```

### **Analytics**
```
GET  /api/dashboard         → Get today's stats, low stock, top products
```

---

## 💾 Database Details

### Products Table
| Column | Type | Notes |
|--------|------|-------|
| id | INT | Primary Key |
| name | VARCHAR(100) | Product name |
| category | VARCHAR(50) | Coffee/Pastry/Cold Drinks/Specialty |
| price | DECIMAL(10,2) | Selling price |
| stock | INT | Current quantity |

### Orders Table
| Column | Type | Notes |
|--------|------|-------|
| id | INT | Primary Key |
| order_number | VARCHAR(50) | Unique receipt number |
| total_amount | DECIMAL(10,2) | Order total |
| payment_method | VARCHAR(50) | Cash/GCash/Card |
| created_at | TIMESTAMP | Transaction time |

### Order Items Table
| Column | Type | Notes |
|--------|------|-------|
| id | INT | Primary Key |
| order_id | INT | Foreign Key to orders |
| product_id | INT | Foreign Key to products |
| quantity | INT | Units sold |
| price | DECIMAL(10,2) | Price at time of sale |

---

## 🎨 Features Highlight

### **User Interface**
✓ Modern gradient design with professional colors  
✓ Fully responsive (works on desktop, tablet, mobile)  
✓ Dark navigation bar with clear menu  
✓ Card-based layouts for easy scanning  
✓ Color-coded status badges  
✓ Interactive charts and graphs  

### **Core Functionality**
✓ Add/remove items from cart  
✓ Real-time stock management  
✓ Multiple payment options  
✓ Automatic receipt generation (saved as text files)  
✓ Search and filter products  
✓ Edit product prices and stock on-the-fly  

### **Data & Analytics**
✓ Sales totals by amount and quantity  
✓ Payment method breakdown  
✓ Top-selling products ranking  
✓ Low stock alerts  
✓ Order history with details  
✓ CSV export functionality  

### **Technical**
✓ RESTful API design  
✓ MySQL database with proper relationships  
✓ Error handling and validation  
✓ Real-time database updates  
✓ Debug mode enabled for development  

---

## 🛠️ Pre-loaded Sample Products

The system comes with 14 ready-to-sell products:

**Coffees (₱100-₱140)**
- Espresso, Americano, Latte, Cappuccino, Mocha, Macchiato, Flat White

**Pastries (₱80-₱120)**
- Croissant, Cheesecake, Chocolate Cake, Muffin

**Cold Drinks (₱115-₱125)**
- Iced Coffee, Iced Latte

**Specialty (₱150)**
- Matcha Latte

All products have initial stock quantities loaded.

---

## ⚙️ Configuration

### Database Connection
To change database credentials, edit `database/connection.py`:

```python
db = mysql.connector.connect(
    host="localhost",      # MySQL host
    user="root",           # MySQL username
    password="",           # MySQL password
    database="coffee_pos"  # Database name
)
```

### Flask Settings
In `app.py`, you can modify:

```python
if __name__ == "__main__":
    app.run(debug=True, host="localhost", port=5000)
    # debug=True for development (auto-reload on changes)
    # host="0.0.0.0" to allow remote connections
    # port=5000 can be changed to any available port
```

---

## 🧪 Testing Workflow

1. **Start Fresh Sale:**
   - Add multiple items
   - Change quantities
   - Remove items
   - Verify cart total

2. **Check Inventory:**
   - Note starting stock for a product
   - Complete a sale with that product
   - Check inventory page
   - Verify stock was deducted

3. **View Reports:**
   - Complete multiple orders
   - Visit reports page
   - Check charts update
   - Verify payment method counts
   - Check top products match sales

4. **Edit Products:**
   - Go to inventory
   - Edit a product's price and stock
   - Verify changes in database
   - Try a new sale at new price

5. **Export Data:**
   - Click "Export to CSV"
   - Open exported file
   - Verify order data is complete

---

## 🔧 Troubleshooting

### **"Connection refused"**
- Check MySQL is running
- Verify credentials in `database/connection.py`
- Ensure `coffee_pos` database exists

### **"Module not found"**
```bash
pip install -r requirements.txt
```

### **Products not showing in POS**
- Run `python setup_db.py` to populate database
- Verify products have `stock > 0`

### **Orders not saving**
- Check browser console for errors (F12)
- Verify database connection
- Check MySQL error log

### **Port already in use**
Change port in app.py:
```python
app.run(debug=True, host="localhost", port=5001)
```
Then access `http://localhost:5001`

---

## 📱 Responsive Design

The system automatically adapts to:
- **Desktop:** Full multi-column layouts
- **Tablet:** Adjusted grid and sidebar placement
- **Mobile:** Single column, optimized touch targets

All pages are fully functional on any device!

---

## 💡 Tips for Use

1. **Fresh Start:** Open Dashboard first to see stats
2. **Fast Checkout:** Use keyboard shortcuts if you add number pad input
3. **Stock Control:** Review inventory regularly for low stock items
4. **Data Export:** Export reports weekly for backup
5. **Category Filter:** Use category buttons to organize menu
6. **Search:** Quick product lookup using search box

---

## 🎯 Next Steps / Future Enhancements

Possible additions you could implement:

- User authentication/login system
- Discount/promotional codes
- Customer loyalty program
- Email receipt functionality
- Refund/return management
- Daily cash register reconciliation
- Advanced inventory alerts
- Multi-location support
- Employee commission tracking
- Real-time dashboard refresh

---

## 📞 Support

All files are well-commented and organized. The system uses:
- **Framework:** Flask (Python)
- **Database:** MySQL
- **Frontend:** HTML5, CSS3, JavaScript
- **Charts:** Chart.js
- **Icons:** Font Awesome 6

Feel free to customize colors, add your own logo, or modify any feature!

---

**Your Coffee Shop POS System is ready to use!** ☕

Visit: **http://localhost:5000** to get started
