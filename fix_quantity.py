import re

def fix_contract_order_flow():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add contractQuantity state
    if 'const [shipToken, setShipToken] = useState("");' in content and 'const [contractQuantity, setContractQuantity]' not in content:
        content = content.replace(
            'const [shipToken, setShipToken] = useState("");',
            'const [shipToken, setShipToken] = useState("");\n                const [contractQuantity, setContractQuantity] = useState(1);'
        )

    # 2. Add Quantity input field to form
    target_field = """                                                <div>
                                                    <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '6px' }}>Consignee Account Name*</label>
                                                    <Input value={shipName} onChange={e => setShipName(e.target.value)} placeholder="e.g. Krithika D.V" />
                                                </div>"""
    
    new_fields = """                                                <div>
                                                    <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '6px' }}>Consignee Account Name*</label>
                                                    <Input value={shipName} onChange={e => setShipName(e.target.value)} placeholder="e.g. Krithika D.V" />
                                                </div>
                                                <div>
                                                    <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '6px' }}>Quantity*</label>
                                                    <Input type="number" min="1" value={contractQuantity} onChange={e => setContractQuantity(e.target.value)} placeholder="e.g. 10" />
                                                </div>"""
    
    if target_field in content:
        content = content.replace(target_field, new_fields)

    # 3. Update handleCheckout itemsArray calculation
    old_items_array = """                const itemsArray = Object.keys(basket).map(pid => ({
                    product_id: parseInt(pid),
                    quantity: basket[pid]
                }));"""
                
    new_items_array = """                const globalQty = parseInt(contractQuantity) || 1;
                const itemsArray = Object.keys(basket).map(pid => ({
                    product_id: parseInt(pid),
                    quantity: globalQty
                }));"""
                
    if old_items_array in content:
        content = content.replace(old_items_array, new_items_array)

    # 4. Update Success Messages
    # Token checkout success
    old_success_token = """setSuccessMsg(`Order authorized under recovery protocols. Emergency dispatcher initialized. Invoiced ₹${parseFloat(data.total_amount).toFixed(2)} safely to prepaid B2B escrow contracts.`);"""
    new_success_token = """setSuccessMsg("Your order will be delivered within 2-3 hours.");"""
    content = content.replace(old_success_token, new_success_token)
    
    # Regular checkout success
    old_success_regular = """setSuccessMsg(`Order registered cleanly in customer accounts. Invoiced total: ₹${parseFloat(data.total_amount).toFixed(2)}.`);"""
    new_success_regular = """setSuccessMsg("Your order will be delivered within 2-3 hours.");"""
    content = content.replace(old_success_regular, new_success_regular)
    
    # 5. Fix Admin Side rendering of quantity
    # There are two places: regular ledger and the drawer for order details
    old_admin_render_1 = """<span>📦 {item.product_name} (x{item.quantity}) {item.is_redundancy_gift && <Tag color="green" style={{ fontSize: '9px', marginLeft: '5px' }}>Redundancy spare Failsafe</Tag>}</span>"""
    new_admin_render_1 = """<span>📦 {item.product_name} x{item.quantity} {item.is_redundancy_gift && <Tag color="green" style={{ fontSize: '9px', marginLeft: '5px' }}>Redundancy spare Failsafe</Tag>}</span>"""
    content = content.replace(old_admin_render_1, new_admin_render_1)
    
    old_admin_render_2 = """<span>📦 {item.product_name} (x{item.quantity}) {item.is_redundancy_gift && <Tag color="green" style={{ fontSize: '10px', marginLeft: '8px' }}>Redundancy spare Failsafe</Tag>}</span>"""
    new_admin_render_2 = """<span>📦 {item.product_name} x{item.quantity} {item.is_redundancy_gift && <Tag color="green" style={{ fontSize: '10px', marginLeft: '8px' }}>Redundancy spare Failsafe</Tag>}</span>"""
    content = content.replace(old_admin_render_2, new_admin_render_2)
    
    # Another occurrence (line 1304)
    old_admin_render_3 = """📦 {log.product_name} (x{log.quantity})"""
    new_admin_render_3 = """📦 {log.product_name} x{log.quantity}"""
    content = content.replace(old_admin_render_3, new_admin_render_3)

    # In case there are other variations
    content = re.sub(r'\(x\{([^}]+)\}\)', r'x{\1}', content)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Frontend updated successfully!")

fix_contract_order_flow()
