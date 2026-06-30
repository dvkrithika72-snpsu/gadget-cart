import re

def update_app_py():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update SQL query to filter out delivered orders
    old_sql = """    cur.execute('''
        SELECT order_id, customer_name, total_amount, payment_method, order_status, shipping_address
        FROM customer_orders
        ORDER BY order_id DESC LIMIT 20
    ''')"""
    
    new_sql = """    cur.execute('''
        SELECT order_id, customer_name, total_amount, payment_method, order_status, shipping_address
        FROM customer_orders
        WHERE order_status != 'Escrow Released & SLA Settled'
        ORDER BY order_id DESC LIMIT 20
    ''')"""
    content = content.replace(old_sql, new_sql)

    # 2. Update the signed_capital logic
    # We need to fetch the current balance and pass it correctly
    
    old_loop_start = """    for row in orders:
        order_id = row['order_id']"""
        
    new_loop_start = """    for row in orders:
        order_id = row['order_id']
        cur.execute("SELECT pre_paid_balance FROM enterprise_escrow WHERE client_name = ?", (row['customer_name'],))
        escrow_row = cur.fetchone()
        current_balance = float(escrow_row['pre_paid_balance']) if escrow_row else 1000000.0"""
        
    content = content.replace(old_loop_start, new_loop_start)
    
    old_signed_capital = """"signed_capital": float(row['total_amount']) * random.randint(5, 15),"""
    new_signed_capital = """"signed_capital": current_balance + float(row['total_amount']),"""
    content = content.replace(old_signed_capital, new_signed_capital)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
        print("Updated app.py successfully")

update_app_py()
