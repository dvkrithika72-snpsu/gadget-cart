import re

with open('app.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Imports
code = code.replace('import psycopg2\nfrom psycopg2.extras import RealDictCursor', 'import sqlite3')

# 2. Connection
conn_code = '''def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "iot_exchange"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", ""),
        port=os.getenv("DB_PORT", "5433")
    )'''
conn_code_new = '''def get_db_connection():
    return sqlite3.connect("gadget_cart.db")'''
code = code.replace(conn_code, conn_code_new)

# 3. Replace placeholders in app.py
code = code.replace('%s', '?')
# Fix the %s used in python format string for the search query!
# Original: query += " AND (p.name ILIKE %s OR p.category ILIKE %s OR p.description ILIKE %s)"
# Replaced: query += " AND (p.name ILIKE ? OR p.category ILIKE ? OR p.description ILIKE ?)"
# But wait, python formatting for the ILIKE %s logic?
# In python: params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])
# wait, f"%{search}%" is fine because % is literal.
# ILIKE -> LIKE
code = code.replace('ILIKE', 'LIKE')

# 4. FOR UPDATE
code = code.replace(' FOR UPDATE', '')

# 5. RETURNING order_id
insert_order = '''INSERT INTO customer_orders (customer_name, shipping_address, payment_method, order_status, total_amount)
        VALUES (?, ?, ?, ?, ?) RETURNING order_id;
    ", (customer_name, shipping_address, payment_method, order_status, total_amount))
    order_id = cur.fetchone()[0]'''
insert_order_new = '''INSERT INTO customer_orders (customer_name, shipping_address, payment_method, order_status, total_amount)
        VALUES (?, ?, ?, ?, ?);
    ", (customer_name, shipping_address, payment_method, order_status, total_amount))
    order_id = cur.lastrowid'''
code = code.replace(insert_order, insert_order_new)

# 6. RealDictCursor -> row_factory
code = code.replace('cur = conn.cursor(cursor_factory=RealDictCursor)', 'conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))\n        cur = conn.cursor()')

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(code)


with open('init_db.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Imports
code = code.replace('import psycopg2', 'import sqlite3')

# 2. Connection
conn_code = '''def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "iot_exchange"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", ""),
        port=os.getenv("DB_PORT", "5433")
    )'''
conn_code_new = '''def get_db_connection():
    return sqlite3.connect("gadget_cart.db")'''
code = code.replace(conn_code, conn_code_new)

# 3. Schema types
code = code.replace('SERIAL PRIMARY KEY', 'INTEGER PRIMARY KEY AUTOINCREMENT')
code = code.replace('CASCADE', '')
code = code.replace('ON DELETE ', '')  # ON DELETE CASCADE already removed, this just in case? No, better explicit:
# "REFERENCES products(product_id) ON DELETE CASCADE" -> "REFERENCES products(product_id)"
# Actually, wait, replacing CASCADE replaced part of ON DELETE CASCADE.
code = code.replace('ON DELETE', '') # Now it's "REFERENCES products(product_id)  "

code = code.replace('NUMERIC', 'REAL')
code = code.replace('VARCHAR', 'TEXT')
# BOOLEAN -> INTEGER is not strictly needed as SQLite is fine with BOOLEAN keywords.

# 4. Insert statements
code = code.replace('%s', '?')

# 5. Insert RETURNING
insert_ret1 = '''INSERT INTO products (name, category, operating_voltage, protocol, description)
            VALUES (?, ?, ?, ?, ?) RETURNING product_id;
        ", (p["name"], p["category"], p["operating_voltage"], p["protocol"], p["description"]))
        prod_id = cur.fetchone()[0]'''
insert_ret1_new = '''INSERT INTO products (name, category, operating_voltage, protocol, description)
            VALUES (?, ?, ?, ?, ?);
        ", (p["name"], p["category"], p["operating_voltage"], p["protocol"], p["description"]))
        prod_id = cur.lastrowid'''
code = code.replace(insert_ret1, insert_ret1_new)

insert_ret2 = '''INSERT INTO customer_orders (customer_name, shipping_address, payment_method, order_status, total_amount)
            VALUES (?, ?, ?, ?, ?) RETURNING order_id;
        ", (o["customer"], o["address"], o["payment"], o["status"], o["total"]))
        ord_id = cur.fetchone()[0]'''
insert_ret2_new = '''INSERT INTO customer_orders (customer_name, shipping_address, payment_method, order_status, total_amount)
            VALUES (?, ?, ?, ?, ?);
        ", (o["customer"], o["address"], o["payment"], o["status"], o["total"]))
        ord_id = cur.lastrowid'''
code = code.replace(insert_ret2, insert_ret2_new)

# 6. ON CONFLICT
# In sqlite, UPSERT works since 3.24.0. The syntax is:
# ON CONFLICT(client_name) DO UPDATE SET ...
# PostgreSQL syntax used here is exactly identical to SQLite!
# So we can keep it as is.

with open('init_db.py', 'w', encoding='utf-8') as f:
    f.write(code)
