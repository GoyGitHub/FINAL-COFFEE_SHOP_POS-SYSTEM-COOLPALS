from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from database.connection import get_db
from receipt.receipt import generate_receipt_number, generate_receipt_file
from datetime import datetime
import os
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

# Configure Flask to look for templates in 'template' folder
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'template'))
app = Flask(__name__, template_folder=template_dir)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-change-me")


def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("login", next=request.path))
        return view_func(*args, **kwargs)

    return wrapper


def api_login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            return jsonify({"error": "Unauthorized"}), 401
        return view_func(*args, **kwargs)

    return wrapper


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    username = (request.form.get("username") or "").strip()
    password = request.form.get("password") or ""

    if not username or not password:
        return render_template("login.html", error="Please enter username and password."), 400

    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, username, password_hash, role FROM users WHERE username = %s LIMIT 1",
            (username,),
        )
        user = cursor.fetchone()

        if not user or not check_password_hash(user["password_hash"], password):
            cursor.close()
            db.close()
            return render_template("login.html", error="Invalid username or password."), 401

        session["user_id"] = user["id"]
        session["username"] = user["username"]
        session["role"] = user.get("role") or "staff"

        cursor.execute("UPDATE users SET last_login_at = NOW() WHERE id = %s", (user["id"],))
        db.commit()
        cursor.close()
        db.close()

        next_url = request.args.get("next") or url_for("index")
        return redirect(next_url)
    except Exception:
        return render_template("login.html", error="Login failed. Please try again."), 500


@app.route("/logout", methods=["POST", "GET"])
def logout():
    session.clear()
    return redirect(url_for("login"))

# Homepage route
@app.route("/")
@login_required
def index():
    return render_template("index.html")

# POS Page route
@app.route("/pos")
@login_required
def pos():
    return render_template("pos.html")

# Inventory Page route
@app.route("/inventory")
@login_required
def inventory():
    return render_template("inventory.html")

# Reports Page route
@app.route("/reports")
@login_required
def reports():
    return render_template("reports.html")

# Get all categories
@app.route("/api/categories", methods=["GET"])
@api_login_required
def get_categories():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT id, name FROM categories ORDER BY id")
        categories = cursor.fetchall()
        cursor.close()
        db.close()
        return jsonify(categories)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get all products
@app.route("/api/products", methods=["GET"])
@api_login_required
def get_products():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.id, p.name, COALESCE(c.name, 'General') as category, p.price, p.stock 
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            WHERE p.stock > 0
        """)
        products = cursor.fetchall()
        cursor.close()
        db.close()
        return jsonify(products)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get all products including out of stock
@app.route("/api/inventory", methods=["GET"])
@api_login_required
def get_inventory():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.id, p.name, COALESCE(c.name, 'General') as category, p.price, p.stock 
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            ORDER BY c.name, p.name
        """)
        products = cursor.fetchall()
        cursor.close()
        db.close()
        return jsonify(products)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Update product stock
@app.route("/api/product/<int:product_id>", methods=["PUT"])
@api_login_required
def update_product(product_id):
    try:
        data = request.json
        db = get_db()
        cursor = db.cursor()
        
        if "stock" in data:
            cursor.execute("UPDATE products SET stock = %s WHERE id = %s", (data["stock"], product_id))
        if "price" in data:
            cursor.execute("UPDATE products SET price = %s WHERE id = %s", (data["price"], product_id))
        
        db.commit()
        cursor.close()
        db.close()
        return jsonify({"message": "Product updated successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Create order route
@app.route("/api/order", methods=["POST"])
@api_login_required
def create_order():
    try:
        data = request.json

        # Validate request
        if not data or "items" not in data or "payment_method" not in data:
            return jsonify({"error": "Invalid request. Must include 'items' and 'payment_method'."}), 400

        items = data["items"]
        payment_method = data["payment_method"]

        db = get_db()
        cursor = db.cursor()

        total = sum(float(item["price"]) * int(item["quantity"]) for item in items)

        # Insert into orders
        cursor.execute(
            "INSERT INTO orders (total_amount, payment_method) VALUES (%s, %s)",
            (total, payment_method)
        )
        order_id = cursor.lastrowid
        order_number = generate_receipt_number(order_id)

        cursor.execute(
            "UPDATE orders SET order_number=%s WHERE id=%s",
            (order_number, order_id)
        )

        # Insert order items and update stock
        for item in items:
            price = float(item["price"])
            quantity = int(item["quantity"])
            subtotal = price * quantity

            cursor.execute("""
            INSERT INTO order_items (order_id, product_id, quantity, price, subtotal)
            VALUES (%s,%s,%s,%s,%s)
            """, (
                order_id,
                item["id"],
                quantity,
                price,
                subtotal
            ))

            # Update product stock
            cursor.execute("""
            UPDATE products SET stock = stock - %s WHERE id = %s
            """, (item["quantity"], item["id"]))

        db.commit()
        cursor.close()
        db.close()

        # Generate receipt file
        generate_receipt_file(order_number, items, total, payment_method)

        return jsonify({
            "message": "Order completed successfully",
            "receipt_number": order_number
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get all orders
@app.route("/api/orders", methods=["GET"])
@api_login_required
def get_orders():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, order_number, total_amount, payment_method, created_at,
                   (SELECT COUNT(*) FROM order_items WHERE order_id = orders.id) as item_count
            FROM orders ORDER BY created_at DESC
        """)
        orders = cursor.fetchall()
        cursor.close()
        db.close()
        return jsonify(orders)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get order details with items
@app.route("/api/order/<int:order_id>", methods=["GET"])
@api_login_required
def get_order_details(order_id):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT id, order_number, total_amount, payment_method, created_at 
            FROM orders WHERE id = %s
        """, (order_id,))
        order = cursor.fetchone()
        
        if not order:
            return jsonify({"error": "Order not found"}), 404
        
        cursor.execute("""
            SELECT oi.id, oi.product_id, p.name, oi.quantity, oi.price, oi.subtotal
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = %s
        """, (order_id,))
        items = cursor.fetchall()
        
        order["items"] = items
        cursor.close()
        db.close()
        return jsonify(order)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get dashboard statistics
@app.route("/api/dashboard", methods=["GET"])
@api_login_required
def get_dashboard():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        
        # Total sales today
        cursor.execute("""
            SELECT SUM(total_amount) as total_sales, COUNT(*) as total_orders 
            FROM orders WHERE DATE(created_at) = CURDATE()
        """)
        today = cursor.fetchone()
        
        # Low stock products
        cursor.execute("SELECT id, name, stock FROM products WHERE stock <= 10 ORDER BY stock")
        low_stock = cursor.fetchall()
        
        # Top selling products
        cursor.execute("""
            SELECT p.name, SUM(oi.quantity) as total_sold 
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            GROUP BY oi.product_id ORDER BY total_sold DESC LIMIT 5
        """)
        top_products = cursor.fetchall()
        
        cursor.close()
        db.close()
        
        return jsonify({
            "today_sales": today["total_sales"] or 0,
            "today_orders": today["total_orders"] or 0,
            "low_stock": low_stock,
            "top_products": top_products
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="localhost", port=5000)