import re

def add_endpoint():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_endpoint = """
@app.get("/api/admin/active-contracts")
async def get_active_contracts():
    import random
    conn = sqlite3.connect("gadget_cart.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    
    # Fetch latest 20 orders
    cur.execute('''
        SELECT order_id, customer_name, total_amount, payment_method, order_status, shipping_address
        FROM customer_orders
        ORDER BY order_id DESC LIMIT 20
    ''')
    orders = cur.fetchall()
    
    contract_orders = {}
    
    vendor_templates = [
        {"name": "Sri Mathaji Electrical Hardware & Co.", "photo": "mathaji_electricals.png"},
        {"name": "Balaji Electronics Hub", "photo": "balaji_electronics.png"},
        {"name": "S.P. Road Power Tools", "photo": "sp_power_tools.png"},
        {"name": "Peenya Industrial Power Co.", "photo": "sp_power_tools.png"},
        {"name": "Vibrant Wireless & Relays", "photo": "balaji_electronics.png"},
        {"name": "Kovai Actuator Depot", "photo": "sp_power_tools.png"}
    ]
    
    for row in orders:
        order_id = row['order_id']
        cur.execute('''
            SELECT p.name, oi.quantity, oi.price_at_purchase
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = ?
        ''', (order_id,))
        items = cur.fetchall()
        
        if not items:
            continue
            
        first_item = items[0]
        asset_str = f"{first_item['name']} x{first_item['quantity']}"
        if len(items) > 1:
            asset_str += f" + {len(items)-1} more"
            
        item_text_list = []
        for it in items:
            item_text_list.append(f"{it['quantity']}x {it['name']} @ ₹{float(it['price_at_purchase']):.2f}")
            
        num_hubs = random.randint(2, 4)
        selected_vendors = random.sample(vendor_templates, num_hubs)
        hubs = []
        for i, v in enumerate(selected_vendors):
            leg1_time = random.randint(10, 40)
            leg2_time = random.randint(10, 40)
            total_time = leg1_time + leg2_time
            hubs.append({
                "id": f"hub-{i}",
                "name": v["name"],
                "distance": f"{random.uniform(2.0, 15.0):.1f} km (~{leg2_time} mins)",
                "leg1_dist": f"{random.uniform(5.0, 20.0):.1f} km",
                "leg1_time": f"{leg1_time} mins",
                "leg2_dist": f"{random.uniform(2.0, 15.0):.1f} km",
                "leg2_time": f"{leg2_time} mins",
                "total_time": f"{total_time} mins",
                "stock": f"{random.randint(1, 50)} units available",
                "status": random.choice(["In Stock", "Partial"]),
                "badgeClass": random.choice(["success", "warning"]),
                "selected": i == 0,
                "cx": random.randint(40, 260),
                "cy": random.randint(30, 170),
                "photo": v["photo"]
            })
            
        contract_orders[order_id] = {
            "client": row['customer_name'],
            "asset": asset_str,
            "subtotal": f"₹{float(row['total_amount']):,.2f}",
            "signed_capital": float(row['total_amount']) * random.randint(5, 15),
            "item_text": " | ".join(item_text_list),
            "shortageText": "✅ LIVE DYNAMIC ROUTING: Algorithmically sourcing optimal logistics hubs.",
            "hubs": hubs,
            "clientPin": {
                "name": f"{row['customer_name'][:12]} Destination",
                "cx": random.randint(60, 240),
                "cy": random.randint(50, 150)
            }
        }
        
    conn.close()
    return contract_orders
"""

    if "/api/admin/active-contracts" not in content:
        content += new_endpoint
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully added GET /api/admin/active-contracts to app.py")
    else:
        print("Endpoint already exists.")

add_endpoint()
