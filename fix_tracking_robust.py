import re

def robust_tracking():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_func_pattern = re.compile(r'def simulate_order_tracking\(order_id: int\):.*?print\(f"Tracking error 2: \{e\}"\)', re.DOTALL)
    
    new_func = """def simulate_order_tracking(order_id: int):
    import time
    import threading
    def worker():
        try:
            with open('tracking.log', 'a') as f: f.write(f"Starting {order_id}\\n")
            time.sleep(5)
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
            rec = cur.fetchone()
            with open('tracking.log', 'a') as f: f.write(f"5s rec: {rec}\\n")
            if rec and rec[0] not in ('Cancelled', 'Delivered'):
                cur.execute("UPDATE customer_orders SET order_status = 'Processing' WHERE order_id = ?;", (order_id,))
                conn.commit()
                with open('tracking.log', 'a') as f: f.write("Updated to Processing\\n")
            cur.close()
            conn.close()

            time.sleep(5)
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
            rec = cur.fetchone()
            with open('tracking.log', 'a') as f: f.write(f"10s rec: {rec}\\n")
            if rec and rec[0] not in ('Cancelled', 'Delivered'):
                cur.execute("UPDATE customer_orders SET order_status = 'Delivered' WHERE order_id = ?;", (order_id,))
                conn.commit()
                with open('tracking.log', 'a') as f: f.write("Updated to Delivered\\n")
            cur.close()
            conn.close()
        except Exception as e:
            with open('tracking.log', 'a') as f: f.write(f"Error: {e}\\n")
            
    threading.Thread(target=worker, daemon=True).start()"""

    if old_func_pattern.search(content):
        content = old_func_pattern.sub(new_func, content)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated simulate_order_tracking successfully")
    else:
        print("Could not find simulate_order_tracking to replace")
        
    # Also fix how it is called to ensure it executes immediately!
    # Because now simulate_order_tracking immediately spawns a thread and returns.
    # We can just call it directly instead of using background_tasks!
    old_call = "background_tasks.add_task(simulate_order_tracking, order_id)"
    new_call = "simulate_order_tracking(order_id)"
    
    if old_call in content:
        content = content.replace(old_call, new_call)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Replaced background_tasks call")
    
robust_tracking()
