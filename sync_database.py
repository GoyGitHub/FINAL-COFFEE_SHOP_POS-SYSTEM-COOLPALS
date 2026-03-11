#!/usr/bin/env python3
"""
Database Sync Script - Ensures database has the correct schema and data
"""

import mysql.connector
import sys

def sync_database():
    """Sync and verify database"""
    try:
        # Connect to MySQL
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password=""
        )
        
        cursor = db.cursor()
        print("✓ Connected to MySQL")
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS coffee_pos")
        db.database = "coffee_pos"
        print("✓ Database ready")
        
        # Check existing tables
        cursor.execute("""
            SELECT table_name FROM information_schema.tables 
            WHERE table_schema = 'coffee_pos'
        """)
        existing_tables = [row[0] for row in cursor.fetchall()]
        print(f"✓ Found tables: {existing_tables}")
        
        # Create or update products table
        if 'products' not in existing_tables:
            cursor.execute("""
                CREATE TABLE products (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    category VARCHAR(50) NOT NULL,
                    price DECIMAL(10, 2) NOT NULL,
                    stock INT NOT NULL DEFAULT 0,
                    image_url VARCHAR(200),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            print("✓ Created products table")
        else:
            # Check if table has all required columns
            cursor.execute("DESCRIBE products")
            columns = [row[0] for row in cursor.fetchall()]
            required = ['id', 'name', 'category', 'price', 'stock', 'created_at']
            for col in required:
                if col not in columns:
                    if col == 'category':
                        cursor.execute("ALTER TABLE products ADD COLUMN category VARCHAR(50)")
                    elif col == 'image_url':
                        cursor.execute("ALTER TABLE products ADD COLUMN image_url VARCHAR(200)")
            print("✓ Products table verified")
        
        # Create orders table
        if 'orders' not in existing_tables:
            cursor.execute("""
                CREATE TABLE orders (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    order_number VARCHAR(50) UNIQUE,
                    total_amount DECIMAL(10, 2) NOT NULL,
                    payment_method VARCHAR(50) NOT NULL,
                    status VARCHAR(50) DEFAULT 'completed',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            print("✓ Created orders table")
        else:
            print("✓ Orders table exists")
        
        # Create order_items table
        if 'order_items' not in existing_tables:
            cursor.execute("""
                CREATE TABLE order_items (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    order_id INT NOT NULL,
                    product_id INT NOT NULL,
                    quantity INT NOT NULL,
                    price DECIMAL(10, 2) NOT NULL,
                    subtotal DECIMAL(10, 2) NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            """)
            print("✓ Created order_items table")
        else:
            print("✓ Order items table exists")
        
        # Check if products have data
        cursor.execute("SELECT COUNT(*) FROM products")
        count = cursor.fetchone()[0]
        
        if count == 0:
            # Insert sample products
            products = [
                ('Espresso', 'Coffee', 100, 50),
                ('Americano', 'Coffee', 110, 45),
                ('Latte', 'Coffee', 120, 40),
                ('Cappuccino', 'Coffee', 130, 35),
                ('Mocha', 'Coffee', 140, 30),
                ('Macchiato', 'Coffee', 125, 25),
                ('Flat White', 'Coffee', 135, 20),
                ('Croissant', 'Pastry', 90, 60),
                ('Cheesecake', 'Pastry', 120, 35),
                ('Chocolate Cake', 'Pastry', 110, 25),
                ('Muffin', 'Pastry', 80, 50),
                ('Iced Coffee', 'Cold Drinks', 115, 40),
                ('Iced Latte', 'Cold Drinks', 125, 35),
                ('Matcha Latte', 'Specialty', 150, 30),
            ]
            
            for product in products:
                cursor.execute(
                    "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)",
                    product
                )
            
            db.commit()
            print(f"✓ Added {len(products)} sample products")
        else:
            print(f"✓ Database has {count} products")
        
        cursor.close()
        db.close()
        
        print("\n✅ Database sync completed successfully!")
        return True
        
    except mysql.connector.Error as err:
        print(f"❌ Database error: {err}")
        if err.errno == 2003:
            print("   → Make sure MySQL is running (XAMPP Control Panel)")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    if sync_database():
        print("\nYou're ready to run: python app.py")
    else:
        print("\nDatabase sync failed. Please fix the errors above.")
        sys.exit(1)
