import re

def fix_app_py():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix atomic_checkout_service
    old_checkout = """        conn.commit()
        cur.close()
        conn.close()
        return {"""
    
    new_checkout = """        conn.commit()
        cur.close()
        conn.close()
        
        # Fire background tracking simulation
        background_tasks.add_task(simulate_order_tracking, order_id)
        
        return {"""

    if old_checkout in content:
        content = content.replace(old_checkout, new_checkout, 1)
        print("Fixed atomic_checkout_service")
    else:
        print("Could not find old_checkout")

    # Fix failover_token_checkout_service
    old_failover = """        if contact_phone:
            background_tasks.add_task(dispatch_sms_gateway, contact_phone, payload.customer_name)

        return {"""
        
    new_failover = """        if contact_phone:
            background_tasks.add_task(dispatch_sms_gateway, contact_phone, payload.customer_name)

        # Fire background tracking simulation
        background_tasks.add_task(simulate_order_tracking, order_id)

        return {"""

    if old_failover in content:
        content = content.replace(old_failover, new_failover, 1)
        print("Fixed failover_token_checkout_service")
    else:
        print("Could not find old_failover")

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("app.py updated successfully!")

fix_app_py()
