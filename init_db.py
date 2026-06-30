import sqlite3
import random

def get_db_connection():
    return sqlite3.connect("gadget_cart.db")

def init_database():
    print("Connecting to SQLite database to build schema...")
    conn = get_db_connection()
    cur = conn.cursor()

    # Drop existing tables
    tables_to_drop = [
        "order_items", "customer_orders", "hardware_thresholds", "inventory", 
        "wishlist_items", "product_reviews", "products", "enterprise_escrow"
    ]
    for table in tables_to_drop:
        cur.execute(f"DROP TABLE IF EXISTS {table};")

    print("Creating tables...")
    cur.execute("""CREATE TABLE enterprise_escrow (
        client_name TEXT(100) PRIMARY KEY, pre_paid_balance REAL(15, 2) NOT NULL,
        active_sla_tier TEXT(50) NOT NULL, contact_phone TEXT(20) NOT NULL
    );""")
    cur.execute("""CREATE TABLE products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT(100) UNIQUE NOT NULL,
        category TEXT(50) NOT NULL, operating_voltage REAL(5, 2) NOT NULL,
        protocol TEXT(100) NOT NULL, description TEXT
    );""")
    cur.execute("""CREATE TABLE inventory (
        product_id INT PRIMARY KEY REFERENCES products(product_id), price REAL(12, 2) NOT NULL,
        stock_count INT NOT NULL CHECK (stock_count >= 0)
    );""")
    cur.execute("""CREATE TABLE hardware_thresholds (
        product_id INT PRIMARY KEY REFERENCES products(product_id), max_temp_celsius REAL(5, 2) NOT NULL,
        max_voltage REAL(5, 2) NOT NULL
    );""")
    cur.execute("""CREATE TABLE customer_orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT, customer_name TEXT(100) NOT NULL REFERENCES enterprise_escrow(client_name),
        shipping_address TEXT NOT NULL, payment_method TEXT(50) NOT NULL,
        order_status TEXT(100) NOT NULL, total_amount REAL(15, 2) NOT NULL, ordered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );""")
    cur.execute("""CREATE TABLE order_items (
        item_id INTEGER PRIMARY KEY AUTOINCREMENT, order_id INT NOT NULL REFERENCES customer_orders(order_id),
        product_id INT NOT NULL REFERENCES products(product_id), quantity INT NOT NULL CHECK (quantity > 0),
        price_at_purchase REAL(12, 2) NOT NULL, is_redundancy_gift BOOLEAN DEFAULT FALSE
    );""")
    cur.execute("""CREATE TABLE wishlist_items (
        wishlist_id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INT UNIQUE NOT NULL REFERENCES products(product_id),
        saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );""")
    cur.execute("""CREATE TABLE product_reviews (
        review_id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INT NOT NULL REFERENCES products(product_id),
        customer_name TEXT(100) NOT NULL, rating_stars INT CHECK (rating_stars >= 1 AND rating_stars <= 5),
        feedback_text TEXT, reviewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );""")

    print("Seeding B2B escrow accounts...")
    escrow_data = [
        ("Krithika D.V", 1000000.00, "Critical Priority", "+91 9380230827"),
        ("geethac.h", 1000000.00, "Critical Priority", "+91 7259279933"),
        ("janu", 1000000.00, "Standard Priority", "+91 7676005236"),
        ("Krithi", 1000000.00, "Critical Priority", "+91 0000000000")
    ]
    cur.executemany("INSERT INTO enterprise_escrow (client_name, pre_paid_balance, active_sla_tier, contact_phone) VALUES (?, ?, ?, ?)", escrow_data)

    print("Seeding massive 1000-item hardware catalog...")
    categories = ["Microcontroller", "Sensor", "Actuator", "Communication Module", "Power Management", "Display", "Motor", "Logic IC", "Passive Component", "Connector"]
    
    pid = 1
    for cat in categories:
        for i in range(1, 101):
            name = f"{cat} Model {i}-{random.randint(1000,9999)}"
            desc = f"Industrial grade {cat.lower()} designed for high-reliability IoT and edge applications. Features robust telemetry and extended lifecycle support."
            voltage = 3.3
            protocol = "I2C/SPI"
            if cat == "Sensor": protocol = "I2C"
            elif cat == "Communication Module": protocol = "UART/SPI"
            elif cat == "Power Management": voltage = 12.0
            price = round(random.uniform(10.0, 5000.0), 2)
            stock = random.randint(10, 500)
            max_temp = random.choice([85.0, 105.0, 125.0])
            max_voltage = 5.5 if voltage == 3.3 else 28.0
            
            cur.execute("INSERT INTO products (product_id, name, category, operating_voltage, protocol, description) VALUES (?, ?, ?, ?, ?, ?)", (pid, name, cat, voltage, protocol, desc))
            cur.execute("INSERT INTO inventory (product_id, price, stock_count) VALUES (?, ?, ?)", (pid, price, stock))
            cur.execute("INSERT INTO hardware_thresholds (product_id, max_temp_celsius, max_voltage) VALUES (?, ?, ?)", (pid, max_temp, max_voltage))
            pid += 1

    conn.commit()
    cur.close()
    conn.close()
    print("Database built and seeded successfully with 1000 items!")

if __name__ == "__main__":
    init_database()
