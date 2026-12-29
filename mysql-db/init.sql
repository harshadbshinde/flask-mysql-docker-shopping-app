
USE shopping_db;

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    image_url VARCHAR(500)
);

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,

    FOREIGN KEY (order_id)
        REFERENCES orders(id),

    FOREIGN KEY (product_id)
        REFERENCES products(id)
);

INSERT INTO products
(name, description, price, image_url)
VALUES

(
    'Laptop',
    'Dell Inspiron Laptop',
    55000.00,
    'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600'
),

(
    'Mobile',
    'Samsung Smartphone',
    25000.00,
    'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600'
),

(
    'Headphones',
    'Wireless Bluetooth Headphones',
    2000.00,
    'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600'
),

(
    'Keyboard',
    'Mechanical Gaming Keyboard',
    1500.00,
    'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600'
),

(
    'Mouse',
    'Wireless Optical Mouse',
    800.00,
    'https://images.unsplash.com/photo-1527814050087-3793815479db?w=600'
),

(
    'Monitor',
    '24 Inch Full HD Monitor',
    12000.00,
    'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=600'
);
