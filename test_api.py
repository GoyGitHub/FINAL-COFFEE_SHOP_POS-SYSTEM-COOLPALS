#!/usr/bin/env python3
"""Quick test script to verify API endpoints"""

from database.connection import get_db

print("Testing database connection and queries...\n")

try:
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Check orders
    cursor.execute("SELECT COUNT(*) as count FROM orders")
    order_count = cursor.fetchone()
    print(f"✓ Total orders in database: {order_count['count']}")
    
    # Fetch recent orders
    cursor.execute("""
        SELECT id, order_number, total_amount, payment_method, created_at,
               (SELECT COUNT(*) FROM order_items WHERE order_id = orders.id) as item_count
        FROM orders ORDER BY created_at DESC
    """)
    orders = cursor.fetchall()
    
    if orders:
        print(f"\n✓ Found {len(orders)} orders:\n")
        for order in orders:
            print(f"  - Order #{order['order_number']}")
            print(f"    Amount: PHP {order['total_amount']}")
            print(f"    Payment: {order['payment_method']}")
            print(f"    Items: {order['item_count']}")
            print(f"    Created: {order['created_at']}\n")
    else:
        print("\n⚠ No orders found in database")
        print("  (Create orders using the POS page at http://localhost:5000/pos)")
    
    cursor.close()
    db.close()
    print("✅ Database connection successful!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
