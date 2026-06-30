import re

def update_order_endpoints():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add simulate_order_tracking function
    import_index = content.find('import ')
    if 'import asyncio' not in content:
        content = content[:import_index] + "import asyncio\n" + content[import_index:]

    tracking_func = """
async def simulate_order_tracking(order_id: int):
    # Wait 15 seconds, then update to Processing
    await asyncio.sleep(15)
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
    await asyncio.sleep(15)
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
        print(f"Tracking error 2: {e}")

"""
    if 'simulate_order_tracking' not in content:
        # Insert it before atomic_checkout_service
        insert_idx = content.find('def atomic_checkout_service')
        content = content[:insert_idx] + tracking_func + content[insert_idx:]

    # 2. Update /api/orders endpoint to use BackgroundTasks
    old_atomic = """@app.post("/api/orders")
def atomic_checkout_service(payload: OrderPayload):"""
    new_atomic = """@app.post("/api/orders")
def atomic_checkout_service(payload: OrderPayload, background_tasks: BackgroundTasks):"""
    content = content.replace(old_atomic, new_atomic)

    # In atomic_checkout_service, find where order_id is obtained and add background task
    atomic_end = content.find('return {"status": "success", "order_id": order_id, "message": "Transaction committed successfully."}')
    if atomic_end != -1 and 'background_tasks.add_task(simulate_order_tracking, order_id)' not in content[atomic_end-100:atomic_end]:
        content = content[:atomic_end] + 'background_tasks.add_task(simulate_order_tracking, order_id)\n        ' + content[atomic_end:]

    # 3. Update /api/orders/checkout-token
    # It already has background_tasks. Find where order_id is returned and add the task.
    token_end = content.find('return {"status": "success", "order_id": order_id, "message": "Global B2B token utilized. SLA contract bound."}')
    if token_end != -1 and 'background_tasks.add_task(simulate_order_tracking, order_id)' not in content[token_end-100:token_end]:
        content = content[:token_end] + 'background_tasks.add_task(simulate_order_tracking, order_id)\n        ' + content[token_end:]

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated app.py order tracking background tasks successfully!")

update_order_endpoints()
