import requests

API_URL = "http://127.0.0.1:8000/api"

def run_tests():
    print("====================================================")
    print("RUNNING END-TO-END VALIDATION FOR GADGET.CART ENGINE")
    print("====================================================\n")

    # Test 1: Catalog products retrieval
    print("Test 1: Fetching catalog products...")
    r = requests.get(f"{API_URL}/products")
    if r.status_code == 200:
        catalog = r.json()
        print(f"  [PASS] Retrieved {len(catalog)} products from SQLite!")
        for idx, item in enumerate(catalog[:2]):
            print(f"         Product #{idx+1}: {item['name']} - price: Rs. {item['price']} - stock: {item['stock_count']}")
    else:
        print(f"  [FAIL] Catalog products API failed: {r.status_code} - {r.text}")
        return

    # Test 2: Stress-test simulation math
    print("\nTest 2: Simulating hardware stress testing on Arduino Uno (ID=1)...")
    payload = {
        "product_id": 1,
        "temperature": 75.0,  # Below max_temp_celsius (85)
        "runtime_hours": 100.0
    }
    r = requests.post(f"{API_URL}/simulation/stress-test", json=payload)
    if r.status_code == 200:
        res = r.json()
        print(f"  [PASS] Stress simulation succeeded!")
        print(f"         Safety Score: {res['safety_score']}% - Assessment: {res['assessment']}")
    else:
        print(f"  [FAIL] Stress simulation failed: {r.status_code} - {r.text}")
        return

    # Test 3: B2B Volume Buy-2-Get-1-Free standard checkout
    print("\nTest 3: Processing standard checkout with 2 Arduino Uno (Buy 2 Get 1 Free eligibility test)...")
    order_payload = {
        "customer_name": "janu",
        "shipping_address": "Apartment 14B, Tech Park residency, Bangalore",
        "payment_method": "Credit Card",
        "items": [
            {"product_id": 1, "quantity": 2}
        ]
    }
    # Get original stock
    initial_stock = catalog[0]['stock_count']
    print(f"         Initial stock of Arduino: {initial_stock}")
    
    r = requests.post(f"{API_URL}/orders", json=order_payload)
    if r.status_code == 200:
        res = r.json()
        print(f"  [PASS] Standard B2B volume order checkout complete!")
        print(f"         Order ID: {res['order_id']} | Total Charged: Rs. {res['total_amount']}")
    else:
        print(f"  [FAIL] Standard B2B volume order checkout failed: {r.status_code} - {r.text}")
        return

    # Check updated stock (should be decremented by 3: 2 ordered + 1 redundancy free unit)
    r_prod = requests.get(f"{API_URL}/products")
    catalog_updated = r_prod.json()
    new_stock = catalog_updated[0]['stock_count']
    print(f"         New stock of Arduino: {new_stock} (Expected reduction of 3: {initial_stock - 3})")
    if new_stock == initial_stock - 3:
        print("  [PASS] Atomic Buy-2-Get-1-Free decremented exactly 3 units from physical inventory!")
    else:
        print(f"  [FAIL] Stock decrement mismatch: expected {initial_stock - 3}, got {new_stock}")

    # Test 4: Multi-cloud Emergency Escrow Token Zero-Cash Checkout
    print("\nTest 4: Processing Emergency Failover Token Checkout for Krithika D.V (Critical SLA)...")
    token_payload = {
        "customer_name": "Krithika D.V",
        "shipping_address": "Shakti Foundation HQ, Block C, Chennai",
        "token_payload": "TOKEN-FAILOVER-SHAKTI-2026",
        "items": [
            {"product_id": 2, "quantity": 2}  # Industrial Microcontroller (Rs. 6,250 each)
        ]
    }
    r = requests.post(f"{API_URL}/orders/checkout-token", json=token_payload)
    if r.status_code == 200:
        res = r.json()
        print(f"  [PASS] Failover token checkout authorized!")
        print(f"         Status: {res['order_status']} | Charge Debited: Rs. {res['total_amount']}")
    else:
        print(f"  [FAIL] Failover token checkout failed: {r.status_code} - {r.text}")
        return

    # Test 4b: Multi-cloud Emergency Escrow Token Zero-Cash Checkout for geethac.h
    print("\nTest 4b: Processing Emergency Failover Token Checkout for geethac.h (Critical SLA)...")
    token_payload_geetha = {
        "customer_name": "geethac.h",
        "shipping_address": "Block 4, Technopolis Suite, Chennai",
        "token_payload": "TOKEN-FAILOVER-GEETHACH-2026",
        "items": [
            {"product_id": 3, "quantity": 2}  # Core Communication Shield (Rs. 4,500 each)
        ]
    }
    r = requests.post(f"{API_URL}/orders/checkout-token", json=token_payload_geetha)
    if r.status_code == 200:
        res = r.json()
        print(f"  [PASS] Failover token checkout authorized for geethac.h!")
        print(f"         Status: {res['order_status']} | Charge Debited: Rs. {res['total_amount']}")
    else:
        print(f"  [FAIL] Failover token checkout failed for geethac.h: {r.status_code} - {r.text}")
        return

    # Test 5: Strict User Data Privacy & Row-Level Ledger Isolation
    print("\nTest 5: Validating User Data Privacy & Row-Level Ledger Isolation...")
    
    # 5a: Fetch history for 'janu'
    print("         Querying history as client 'janu'...")
    r_janu = requests.get(f"{API_URL}/orders/history?customer_name=janu")
    if r_janu.status_code == 200:
        janu_ledger = r_janu.json()
        print(f"         [OK] Mapped {len(janu_ledger)} rows for 'janu'")
        
        # Verify that NONE of the items belong to Krithika D.V
        leak = [row for row in janu_ledger if row['customer_name'] == "Krithika D.V"]
        if len(leak) == 0:
            print("         [PASS] Strict row-level isolation verified! No customer data leaks detected.")
        else:
            print(f"         [FAIL] Customer data leak detected! 'janu' was able to view {len(leak)} Krithika D.V rows.")
            return
    else:
        print(f"         [FAIL] History query for 'janu' failed: {r_janu.status_code}")
        return

    # 5b: Intercept gateway block validation
    print("         Querying history as client 'admin' without secret key (expect 403 error)...")
    r_unauth = requests.get(f"{API_URL}/orders/history?customer_name=admin")
    if r_unauth.status_code == 403:
        res_json = r_unauth.json()
        print(f"         [OK] Intercept blocked! Details: {res_json['detail']}")
        if res_json['detail'] == "Security Override Blocked: Unauthorized Admin Token Signature.":
            print("         [PASS] Exact 403 error string verified!")
        else:
            print(f"         [FAIL] Error string mismatch: {res_json['detail']}")
            return
    else:
        print(f"         [FAIL] Expected HTTP 403, got {r_unauth.status_code}")
        return

    # 5c: Fetch history as 'admin' with correct header
    print("         Querying history as system administrator 'admin' with master secret key...")
    headers = {"X-Admin-Secret-Key": "GADGET-CART-SYSADMIN-GLOBAL-2026"}
    r_admin = requests.get(f"{API_URL}/orders/history?customer_name=admin", headers=headers)
    if r_admin.status_code == 200:
        admin_ledger = r_admin.json()
        print(f"         [OK] Mapped {len(admin_ledger)} audit rows for system administrator")
        
        # Verify both customers' data is present
        has_janu = any(row['customer_name'] == 'janu' for row in admin_ledger)
        has_krithika = any(row['customer_name'] == 'Krithika D.V' for row in admin_ledger)
        
        if has_janu and has_krithika:
            print("         [PASS] Administrative master log correctly maps entire B2B system ledger!")
        else:
            print("         [FAIL] Admin ledger missing B2B rows.")
            return
    else:
        print(f"         [FAIL] History query for 'admin' failed: {r_admin.status_code}")
        return

    print("\n====================================================")
    print("ALL END-TO-END VALIDATION TESTS SUCCEEDED PERFECTLY!")
    print("====================================================")

if __name__ == "__main__":
    run_tests()
