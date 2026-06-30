import random

def patch_init_db():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/init_db.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The original file has `products = [` and `inventory = [` and `thresholds = [`
    # We will just replace the entire seeding block!
    
    # Find the start of product seeding
    seed_start_idx = content.find('print("Seeding robust hardware catalog...")')
    seed_end_idx = content.find('print("Database initialized successfully.")')

    if seed_start_idx == -1 or seed_end_idx == -1:
        print("Could not find seed section")
        return

    new_seeding_logic = '''print("Seeding massive 1000-item hardware catalog...")
    categories = [
        "Microcontroller", "Sensor", "Actuator", "Communication Module", 
        "Power Management", "Display", "Motor", "Logic IC", "Passive Component", "Connector"
    ]
    
    products = []
    inventory = []
    thresholds = []
    
    import random
    import math
    
    pid = 1
    for cat in categories:
        for i in range(1, 101):
            name = f"{cat} Model {i}-{random.randint(100,999)}"
            desc = f"Industrial grade {cat.lower()} designed for high-reliability IoT and edge applications. Features robust telemetry and extended lifecycle support."
            
            # Category specific defaults
            voltage = "3.3V / 5V"
            protocol = "I2C/SPI"
            if cat == "Sensor": protocol = "I2C"
            elif cat == "Communication Module": protocol = "UART/SPI"
            elif cat == "Power Management": voltage = "12V-24V"
            
            price = round(random.uniform(50.0, 5000.0), 2)
            stock = random.randint(10, 500)
            
            max_temp = random.choice([85, 105, 125, 150])
            max_voltage = 5.5 if "5V" in voltage else (28.0 if "24V" in voltage else 4.2)
            
            products.append((pid, name, cat, voltage, protocol, desc))
            inventory.append((pid, price, stock))
            thresholds.append((pid, max_temp, max_voltage))
            pid += 1

    cur.executemany("INSERT INTO products (product_id, name, category, operating_voltage, protocol, description) VALUES (?, ?, ?, ?, ?, ?);", products)
    cur.executemany("INSERT INTO inventory (product_id, price, stock_count) VALUES (?, ?, ?);", inventory)
    cur.executemany("INSERT INTO hardware_thresholds (product_id, max_temp_celsius, max_voltage) VALUES (?, ?, ?);", thresholds)

    # Seed escrow
    print("Seeding B2B Enterprise Escrow...")
    clients = [
        ('Krithika D.V', 500000.00, 'Critical Priority', '+919380230827'),
        ('geethac.h', 350000.00, 'Critical Priority', '+917259279933')
    ]
    cur.executemany("INSERT INTO enterprise_escrow (client_name, pre_paid_balance, active_sla_tier, contact_phone) VALUES (?, ?, ?, ?);", clients)

    conn.commit()
    '''

    new_content = content[:seed_start_idx] + new_seeding_logic + content[seed_end_idx:]

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("Patched init_db.py")

patch_init_db()
