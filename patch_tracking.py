import re

def update_app_py():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Change time.sleep(5) to time.sleep(15) in simulate_order_tracking
    
    old_block = """    def worker():
        try:
            with open('tracking.log', 'a') as f: f.write(f"Starting {order_id} ")
            time.sleep(5)
            conn = get_db_connection()"""
            
    new_block = """    def worker():
        try:
            with open('tracking.log', 'a') as f: f.write(f"Starting {order_id} ")
            time.sleep(15)
            conn = get_db_connection()"""

    old_block2 = """            cur.close()
            conn.close()

            time.sleep(5)
            conn = get_db_connection()"""
            
    new_block2 = """            cur.close()
            conn.close()

            time.sleep(15)
            conn = get_db_connection()"""

    if old_block in content and old_block2 in content:
        content = content.replace(old_block, new_block)
        content = content.replace(old_block2, new_block2)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully updated tracking delays to 15 seconds.")
    else:
        print("Could not find blocks to replace.")

update_app_py()
