import re

def fix_tracking_sync():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_func = """async def simulate_order_tracking(order_id: int):
    # Wait 15 seconds, then update to Processing
    await asyncio.sleep(5)
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
        rec = cur.fetchone()
        if rec and rec[0] not in ('Cancelled', 'Delivered'):
            cur.execute("UPDATE customer_orders SET order_status = 'Processing' WHERE order_id = ?;", (order_id,))
            conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Tracking error 1: {e}")

    # Wait another 15 seconds, then update to Delivered
    await asyncio.sleep(5)
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
        rec = cur.fetchone()
        if rec and rec[0] not in ('Cancelled', 'Delivered'):
            cur.execute("UPDATE customer_orders SET order_status = 'Delivered' WHERE order_id = ?;", (order_id,))
            conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Tracking error 2: {e}")"""
        
    new_func = """def simulate_order_tracking(order_id: int):
    import time
    # Wait 5 seconds, then update to Processing
    time.sleep(5)
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
        rec = cur.fetchone()
        if rec and rec[0] not in ('Cancelled', 'Delivered'):
            cur.execute("UPDATE customer_orders SET order_status = 'Processing' WHERE order_id = ?;", (order_id,))
            conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Tracking error 1: {e}")

    # Wait another 5 seconds, then update to Delivered
    time.sleep(5)
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
        rec = cur.fetchone()
        if rec and rec[0] not in ('Cancelled', 'Delivered'):
            cur.execute("UPDATE customer_orders SET order_status = 'Delivered' WHERE order_id = ?;", (order_id,))
            conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Tracking error 2: {e}")"""

    if old_func in content:
        content = content.replace(old_func, new_func)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated simulate_order_tracking to synchronous def successfully")
    else:
        print("Could not find simulate_order_tracking function block")

fix_tracking_sync()
