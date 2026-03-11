-- Create database
CREATE DATABASE IF NOT EXISTS coffee_pos;
USE coffee_pos;

-- Products table
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    image_url VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Orders table
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_number VARCHAR(50) UNIQUE,
    total_amount DECIMAL(10, 2) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    status VARCHAR(50) DEFAULT 'completed',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Order items table
CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    subtotal DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id)
);

-- Insert sample products
INSERT INTO products (name, category, price, stock) VALUES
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
('Matcha Latte', 'Specialty', 150, 30);
