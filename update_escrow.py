with open('c:/Users/Krithika D V/Documents/iot_marketplace/app.py', 'r', encoding='utf-8') as f:
    c = f.read()

target = '''        cur.execute("SELECT pre_paid_balance FROM enterprise_escrow WHERE client_name = ?;", (customer_name,))
        client = cur.fetchone()
        if not client:
            raise HTTPException(status_code=404, detail=f"Enterprise Escrow profile for '{customer_name}' not found.")
            
        pre_paid_balance = float(client[0])'''

replacement = '''        cur.execute("SELECT pre_paid_balance FROM enterprise_escrow WHERE client_name = ?;", (customer_name,))
        client = cur.fetchone()
        if not client:
            # Auto-create escrow for new authorized users
            cur.execute("INSERT INTO enterprise_escrow (client_name, pre_paid_balance, active_sla_tier, contact_phone) VALUES (?, ?, ?, ?);", 
                       (customer_name, 100000.00, 'Standard Priority', '+10000000000'))
            pre_paid_balance = 100000.00
        else:
            pre_paid_balance = float(client[0])'''

if target in c:
    c = c.replace(target, replacement)
    with open('c:/Users/Krithika D V/Documents/iot_marketplace/app.py', 'w', encoding='utf-8') as f:
        f.write(c)
    print("Replaced successfully")
else:
    print("Target not found")
