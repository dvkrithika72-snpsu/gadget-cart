import asyncio
from fastapi import FastAPI, HTTPException, Header, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
import sqlite3
import os
import math

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

app = FastAPI(title="gadget.cart B2B IoT Engine Core")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db_connection():
    return sqlite3.connect("gadget_cart.db")

# =====================================================================
# PYDANTIC MODEL SCHEMAS
# =====================================================================
class SimulationPayload(BaseModel):
    product_id: int
    temperature: float
    runtime_hours: float

class CartItem(BaseModel):
    product_id: int
    quantity: int

class OrderPayload(BaseModel):
    customer_name: str
    shipping_address: str
    payment_method: str
    items: list[CartItem]

class TokenCheckoutPayload(BaseModel):
    customer_name: str
    shipping_address: str
    token_payload: str
    items: list[CartItem]

class ReviewPayload(BaseModel):
    product_id: int
    customer_name: str
    rating_stars: int = Field(..., ge=1, le=5)
    feedback_text: str

class WishlistPayload(BaseModel):
    product_id: int

class ChatRequest(BaseModel):
    message: str


class ClientRegisterPayload(BaseModel):
    username: str
    password: str

class AdminAuthPayload(BaseModel):
    username: str
    password: str
    master_secret_key: str

# =====================================================================
# SYSTEM TRANSACTION ENGINE & HELPER CORE
# =====================================================================
def process_checkout_transaction(cur, customer_name, shipping_address, payment_method, order_status, items, is_escrow_debit=False):
    total_amount = 0.0
    processed_items = []
    
    for item in items:
        # Get product price and details
        cur.execute("""
            SELECT p.name, p.category, i.price, i.stock_count 
            FROM products p 
            JOIN inventory i ON p.product_id = i.product_id 
            WHERE p.product_id = ?;
        """, (item.product_id,))
        prod = cur.fetchone()
        if not prod:
            raise HTTPException(status_code=404, detail=f"Hardware item with ID {item.product_id} not found in marketplace database.")
            
        p_name, p_category, p_price, p_stock = prod[0], prod[1], float(prod[2]), int(prod[3])
        req_quantity = item.quantity
        
        # innovation: atomic volume Buy 2 Get 1 Free B2B rule
        # Applies if quantity >= 2 and item is Microcontroller or Sensor
        is_eligible = req_quantity >= 2 and (p_category.lower() == "microcontroller" or p_category.lower() == "sensor")
        total_physical_units = req_quantity + 1 if is_eligible else req_quantity
        
        if p_stock < total_physical_units:
            raise HTTPException(
                status_code=400, 
                detail=f"Warehouse stock depletion alert for '{p_name}'. Available: {p_stock} units. Required: {total_physical_units} units (including potential B2B redundancy gifts). Checkout rolled back safely."
            )
            
        # Calculate cost based on requested quantity
        item_total = p_price * req_quantity
        total_amount += item_total
        
        # Store metadata for later insertion
        processed_items.append({
            "product_id": item.product_id,
            "quantity": req_quantity,
            "price_at_purchase": p_price,
            "is_redundancy_gift": False,
            "decrement_stock": req_quantity
        })
        
        if is_eligible:
            processed_items.append({
                "product_id": item.product_id,
                "quantity": 1,
                "price_at_purchase": 0.00,
                "is_redundancy_gift": True,
                "decrement_stock": 1
            })
            
    # Debit prepaid balance for Escrow checkout
    if is_escrow_debit:
        cur.execute("SELECT pre_paid_balance FROM enterprise_escrow WHERE client_name = ?;", (customer_name,))
        client = cur.fetchone()
        if not client:
            # Auto-create escrow for new authorized users
            cur.execute("INSERT INTO enterprise_escrow (client_name, pre_paid_balance, active_sla_tier, contact_phone) VALUES (?, ?, ?, ?);", 
                       (customer_name, 100000.00, 'Standard Priority', '+10000000000'))
            pre_paid_balance = 100000.00
        else:
            pre_paid_balance = float(client[0])
        if pre_paid_balance < total_amount:
            raise HTTPException(
                status_code=400, 
                detail=f"Zero-cash checkout rejected: Insufficient escrow contract balance for client '{customer_name}'. Contract Balance: ₹{pre_paid_balance:,.2f}, Required: ₹{total_amount:,.2f}."
            )
            
        # Update prepaid balance
        new_balance = pre_paid_balance - total_amount
        cur.execute("UPDATE enterprise_escrow SET pre_paid_balance = ? WHERE client_name = ?;", (new_balance, customer_name))
        
    # Create the master transaction order
    cur.execute("""
        INSERT INTO customer_orders (customer_name, shipping_address, payment_method, order_status, total_amount)
        VALUES (?, ?, ?, ?, ?) RETURNING order_id;
    """, (customer_name, shipping_address, payment_method, order_status, total_amount))
    order_id = cur.fetchone()[0]
    
    # Write order items and decrement warehouse stocks
    for pi in processed_items:
        cur.execute("""
            INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase, is_redundancy_gift)
            VALUES (?, ?, ?, ?, ?);
        """, (order_id, pi["product_id"], pi["quantity"], pi["price_at_purchase"], pi["is_redundancy_gift"]))
        
        cur.execute("""
            UPDATE inventory SET stock_count = stock_count - ? WHERE product_id = ?;
        """, (pi["decrement_stock"], pi["product_id"]))
        
    return order_id, total_amount


def dispatch_sms_gateway(contact_phone: str, customer_name: str):
    notification_text = (
        f"[SMS GATEWAY DISPATCH] -> Automated critical alert successfully transmitted to {contact_phone}: "
        f'"ALERT: Emergency Failover Order Confirmed for Client {customer_name}. Secure provisioning has been authorized. '
        f"Priority hardware dispatch and deployment will be fulfilled within a guaranteed 2-hour SLA window."
    )
    print(f"\033[1m{notification_text}\033[0m")


# =====================================================================
# API ENDPOINTS
# =====================================================================

@app.get("/api/products")
def catalog_discovery_service(search: Optional[str] = None, category: Optional[str] = None, page: int = 1, limit: int = 100):
    try:
        conn = get_db_connection()
        conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))
        cur = conn.cursor()
        
        # Base queries
        count_query = "SELECT COUNT(*) as total FROM products p JOIN inventory i ON p.product_id = i.product_id WHERE 1=1"
        data_query = """
            SELECT p.product_id, p.name, p.category, p.operating_voltage, p.protocol, p.description, 
                   i.price, i.stock_count, ht.max_temp_celsius, ht.max_voltage
            FROM products p
            JOIN inventory i ON p.product_id = i.product_id
            JOIN hardware_thresholds ht ON p.product_id = ht.product_id
            WHERE 1=1
        """
        
        params = []
        if search:
            clause = " AND (p.name LIKE ? OR p.category LIKE ? OR p.description LIKE ?)"
            count_query += clause
            data_query += clause
            params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])
        if category and category != "all":
            clause = " AND p.category = ?"
            count_query += clause
            data_query += clause
            params.append(category)
            
        # Execute count
        cur.execute(count_query, params)
        total = cur.fetchone()['total']
        
        # Add Pagination to Data Query
        offset = (page - 1) * limit
        data_query += " ORDER BY p.product_id ASC LIMIT ? OFFSET ?;"
        data_params = params + [limit, offset]
        
        cur.execute(data_query, data_params)
        catalog = cur.fetchall()
        
        cur.close()
        conn.close()
        
        return {"data": catalog, "total": total}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/simulation/stress-test")
def simulate_stress_test(payload: SimulationPayload):
    try:
        conn = get_db_connection()
        conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))
        cur = conn.cursor()
        cur.execute("""
            SELECT max_temp_celsius, max_voltage 
            FROM hardware_thresholds 
            WHERE product_id = ?;
        """, (payload.product_id,))
        thresh = cur.fetchone()
        cur.close()
        conn.close()
        
        if not thresh:
            raise HTTPException(status_code=404, detail="Hardware safety thresholds not defined for this device.")
            
        max_temp = float(thresh["max_temp_celsius"])
        max_volt = float(thresh["max_voltage"])
        
        target_temp = payload.temperature
        runtime_hours = payload.runtime_hours
        
        # Math degradation algorithm (Arrhenius degradation approximation)
        lambda_base = 0.00025  # Base wear factor per hour at standard 25°C
        
        if target_temp <= 25.0:
            thermal_acceleration = 1.0
        else:
            temp_ratio = (target_temp - 25.0) / max((max_temp - 25.0), 1.0)
            thermal_acceleration = 1.0 + 3.5 * (temp_ratio ** 2)
            
        # Immediate damage penalty if temperature exceeds threshold
        damage_penalty = 1.0
        if target_temp > max_temp:
            damage_penalty = 3.0
            
        total_degradation = lambda_base * runtime_hours * thermal_acceleration * damage_penalty
        
        # Compute safety percentage (0 - 100)
        safety_score = 100.0 * math.exp(-total_degradation)
        safety_score = max(0.0, min(100.0, safety_score))
        
        # Pass/Fail Risk Assessment
        assessment = "PASS"
        if safety_score < 70.0 or target_temp > max_temp:
            assessment = "FAIL"
            
        return {
            "product_id": payload.product_id,
            "safety_score": round(safety_score, 2),
            "assessment": assessment,
            "max_temp_celsius": max_temp,
            "max_voltage": max_volt,
            "temperature_tested": target_temp,
            "runtime_tested": runtime_hours
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def simulate_order_tracking(order_id: int):
    import time
    import threading
    def worker():
        try:
            with open('tracking.log', 'a') as f: f.write(f"Starting {order_id} ")
            time.sleep(15)
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
            rec = cur.fetchone()
            with open('tracking.log', 'a') as f: f.write(f"5s rec: {rec} ")
            if rec and rec[0] not in ('Cancelled', 'Delivered'):
                cur.execute("UPDATE customer_orders SET order_status = 'Processing' WHERE order_id = ?;", (order_id,))
                conn.commit()
                with open('tracking.log', 'a') as f: f.write("Updated to Processing ")
            cur.close()
            conn.close()

            time.sleep(15)
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
            rec = cur.fetchone()
            with open('tracking.log', 'a') as f: f.write(f"10s rec: {rec} ")
            if rec and rec[0] not in ('Cancelled', 'Delivered'):
                cur.execute("UPDATE customer_orders SET order_status = 'Delivered' WHERE order_id = ?;", (order_id,))
                conn.commit()
                with open('tracking.log', 'a') as f: f.write("Updated to Delivered ")
            cur.close()
            conn.close()
        except Exception as e:
            with open('tracking.log', 'a') as f: f.write(f"Error: {e} ")
            
    threading.Thread(target=worker, daemon=True).start()

@app.post("/api/orders")
def atomic_checkout_service(payload: OrderPayload, background_tasks: BackgroundTasks):
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        order_id, total_amount = process_checkout_transaction(
            cur, 
            customer_name=payload.customer_name, 
            shipping_address=payload.shipping_address, 
            payment_method=payload.payment_method, 
            order_status="Ordered", 
            items=payload.items,
            is_escrow_debit=False
        )
        
        conn.commit()
        cur.close()
        conn.close()
        
        # Fire background tracking simulation
        simulate_order_tracking(order_id)
        
        return {
            "status": "success", 
            "order_id": order_id, 
            "total_amount": total_amount, 
            "message": "Marketplace physical order registered successfully."
        }
    except HTTPException as e:
        if conn: conn.rollback()
        raise e
    except Exception as e:
        if conn: conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/orders/checkout-token")
def failover_token_checkout_service(payload: TokenCheckoutPayload, background_tasks: BackgroundTasks):
    conn = None
    try:
        valid_failover_tokens = {
            "Krithika D.V": "TOKEN-FAILOVER-SHAKTI-2026",
            "geethac.h": "TOKEN-FAILOVER-GEETHACH-2026"
        }
        expected_token = valid_failover_tokens.get(payload.customer_name, "TOKEN-FAILOVER-GLOBAL-2026")

        print('PAYLOAD TOKEN:', repr(payload.token_payload))
        print('EXPECTED TOKEN:', repr(expected_token))
        if not payload.token_payload or payload.token_payload.strip() != expected_token:
            raise HTTPException(
                status_code=400,
                detail="Failover transaction rejected: Invalid or corrupted Recovery Token signature."
            )

        conn = get_db_connection()
        cur = conn.cursor()

        order_id, total_amount = process_checkout_transaction(
            cur,
            customer_name=payload.customer_name,
            shipping_address=payload.shipping_address,
            payment_method="ESCROW_TOKEN_GRANT",
            order_status="CRITICAL_PRIORITY_DISPATCH",
            items=payload.items,
            is_escrow_debit=True
        )

        cur.execute("SELECT contact_phone FROM enterprise_escrow WHERE client_name = ?;", (payload.customer_name,))
        phone_row = cur.fetchone()
        contact_phone = phone_row[0] if phone_row else None

        conn.commit()
        cur.close()
        conn.close()

        if contact_phone:
            background_tasks.add_task(dispatch_sms_gateway, contact_phone, payload.customer_name)

        # Fire background tracking simulation
        simulate_order_tracking(order_id)

        return {
            "status": "success",
            "order_id": order_id,
            "total_amount": total_amount,
            "payment_method": "ESCROW_TOKEN_GRANT",
            "order_status": "CRITICAL_PRIORITY_DISPATCH",
            "sms_dispatched": bool(contact_phone),
            "message": "Emergency cloud failover node authorized. Prepaid B2B Escrow Funds securely debited."
        }
    except HTTPException as e:
        if conn: conn.rollback()
        raise e
    except Exception as e:
        if conn: conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/admin/auth")
def admin_auth_service(payload: AdminAuthPayload):
    # Accept any registered admin username/password for demo purposes
    if payload.master_secret_key == "GADGET-CART-SYSADMIN-GLOBAL-2026":
        return {"status": "authorized", "token": "GADGET-CART-SYSADMIN-GLOBAL-2026"}
    else:
        raise HTTPException(
            status_code=403,
            detail="Security Override Blocked: Unauthorized Admin Token Signature."
        )


@app.get("/api/orders/history")
def audit_ledger_service(customer_name: str, x_admin_secret_key: Optional[str] = Header(None)):
    try:
        # 🌟 FIXED OVERRIDE: Check the validation parameters string explicitly 
        is_admin_request = (customer_name == 'admin') or (x_admin_secret_key == 'GADGET-CART-SYSADMIN-GLOBAL-2026')
        
        if customer_name == 'admin' and x_admin_secret_key != 'GADGET-CART-SYSADMIN-GLOBAL-2026':
            raise HTTPException(
                status_code=403,
                detail="Security Override Blocked: Unauthorized Admin Token Signature."
            )
                
        conn = get_db_connection()
        conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))
        cur = conn.cursor()
        
        # Admin gets global operational ledger (no WHERE clause), customers are strictly row-isolated.
        if is_admin_request:
            cur.execute("""
                SELECT 
                    co.order_id, 
                    co.customer_name, 
                    co.shipping_address, 
                    co.payment_method, 
                    co.order_status, 
                    co.total_amount, 
                    co.ordered_at,
                    ee.active_sla_tier, 
                    ee.contact_phone,
                    oi.product_id,
                    p.name AS product_name,
                    oi.quantity,
                    oi.price_at_purchase,
                    oi.is_redundancy_gift
                FROM customer_orders co
                LEFT JOIN enterprise_escrow ee ON co.customer_name = ee.client_name
                LEFT JOIN order_items oi ON co.order_id = oi.order_id
                LEFT JOIN products p ON oi.product_id = p.product_id
                ORDER BY co.order_id DESC, co.ordered_at DESC;
            """)
        else:
            cur.execute("""
                SELECT 
                    co.order_id, 
                    co.customer_name, 
                    co.shipping_address, 
                    co.payment_method, 
                    co.order_status, 
                    co.total_amount, 
                    co.ordered_at,
                    ee.active_sla_tier, 
                    ee.contact_phone,
                    oi.product_id,
                    p.name AS product_name,
                    oi.quantity,
                    oi.price_at_purchase,
                    oi.is_redundancy_gift
                FROM customer_orders co
                LEFT JOIN enterprise_escrow ee ON co.customer_name = ee.client_name
                LEFT JOIN order_items oi ON co.order_id = oi.order_id
                LEFT JOIN products p ON oi.product_id = p.product_id
                WHERE co.customer_name = ?
                ORDER BY co.order_id DESC, co.ordered_at DESC;
            """, (customer_name,))
            
        records = cur.fetchall()
        cur.close()
        conn.close()
        return records
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/wishlist")
def fetch_wishlist_service():
    try:
        conn = get_db_connection()
        conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))
        cur = conn.cursor()
        cur.execute("""
            SELECT w.wishlist_id, p.product_id, p.name, p.category, p.operating_voltage, p.protocol, i.price, i.stock_count 
            FROM wishlist_items w 
            JOIN products p ON w.product_id = p.product_id 
            JOIN inventory i ON p.product_id = i.product_id 
            ORDER BY w.saved_at DESC;
        """)
        saved_items = cur.fetchall()
        cur.close()
        conn.close()
        return saved_items
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/wishlist")
def add_to_wishlist_service(payload: WishlistPayload):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO wishlist_items (product_id) 
            VALUES (?) 
            ON CONFLICT (product_id) DO NOTHING;
        """, (payload.product_id,))
        conn.commit()
        cur.close()
        conn.close()
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/wishlist/{product_id}")
def delete_from_wishlist_service(product_id: int):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM wishlist_items WHERE product_id = ?;", (product_id,))
        conn.commit()
        cur.close()
        conn.close()
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/reviews")
def submit_product_review(payload: ReviewPayload):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO product_reviews (product_id, customer_name, rating_stars, feedback_text) 
            VALUES (?, ?, ?, ?);
        """, (payload.product_id, payload.customer_name, payload.rating_stars, payload.feedback_text))
        conn.commit()
        cur.close()
        conn.close()
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/orders/{order_id}/cancel")
def cancel_order(order_id: int, reason: Optional[str] = None):
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT order_id, order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
        rec = cur.fetchone()
        if not rec:
            cur.close()
            conn.close()
            raise HTTPException(status_code=404, detail="Order not found in customer ledger.")
            
        cur.execute("UPDATE customer_orders SET order_status = ? WHERE order_id = ?;", ("Cancelled", order_id))
        
        # Restore stock counts
        cur.execute("SELECT product_id, quantity FROM order_items WHERE order_id = ?;", (order_id,))
        items = cur.fetchall()
        for item in items:
            cur.execute("UPDATE inventory SET stock_count = stock_count + ? WHERE product_id = ?;", (item[1], item[0]))
            
        conn.commit()
        cur.close()
        conn.close()
        return {"status": "success", "message": f"Order #{order_id} has been cleanly cancelled and inventory restored."}
    except HTTPException:
        if conn: conn.rollback()
        raise
    except Exception as e:
        if conn: conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@app.patch("/api/orders/{order_id}/deliver")
def logistics_settlement_service(order_id: int):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute("SELECT order_status FROM customer_orders WHERE order_id = ?;", (order_id,))
        res = cur.fetchone()
        if not res:
            cur.close()
            conn.close()
            raise HTTPException(status_code=404, detail="Order not found")
            
        current_status = res[0]
        
        next_status = current_status
        if current_status == "Ordered" or current_status == "Pending Delivery Settlement":
            next_status = "Shipped"
        elif current_status == "Shipped":
            next_status = "Out for Delivery"
        elif current_status == "Out for Delivery" or current_status == "CRITICAL_PRIORITY_DISPATCH":
            next_status = "Delivered"
        elif current_status == "Delivered":
            next_status = "Escrow Released & SLA Settled"
            
        cur.execute("UPDATE customer_orders SET order_status = ? WHERE order_id = ?;", (next_status, order_id))
        conn.commit()
        cur.close()
        conn.close()
        return {"status": "success", "current_state_logged": next_status}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/chat/assistant")
def chat_assistant_service(payload: ChatRequest):
    try:
        msg = payload.message.lower().strip()
        
        # 1. Greetings & Casual Talk
        if any(w in msg for w in ["good morning", "goodmorning"]):
            response = (
                "🌅 **Good morning!** I hope you've had your coffee! ☕\n\n"
                "I am **Gizmo**, your friendly hardware engineering co-pilot. "
                "My CPU is fully warmed up, database connections to PostgreSQL are running on port `5433`, and I'm ready to help you with:\n"
                "* ⚙️ **Running stress-testing simulations**\n"
                "* 🔐 **Validating failover tokens**\n"
                "* 📊 **Checking prepaid escrow account balances**\n\n"
                "What B2B supply-chain mountain are we climbing today?"
            )
        elif any(w in msg for w in ["good afternoon", "goodafternoon"]):
            response = (
                "☀️ **Good afternoon!** Peak operational hours are in full swing! 🚀\n\n"
                "I am **Gizmo**, your B2B technical companion. All gadget.cart hardware pipelines are healthy. How can I help you optimize your logistics or coordinate emergency dispatches today?"
            )
        elif any(w in msg for w in ["good evening", "goodevening"]):
            response = (
                "🌌 **Good evening!** Dusk has settled, but our B2B logistics queues never sleep! 🌙\n\n"
                "I am **Gizmo**, your elite engineering collaborator. Whether you're running late-night thermal stress tests or reviewing security override protocols, I've got your back. What's on your engineering mind?"
            )
        elif any(w in msg for w in ["how are you", "how are u", "how's it going", "hows it going"]):
            response = (
                "🤖 **I'm doing absolutely fantastic, thank you!** ⚡\n\n"
                "I am currently running at peak clock speed. Here is my live status report:\n"
                "* 🔌 **FastAPI Backend:** Fully responsive on port `8000`!\n"
                "* 🐘 **PostgreSQL Node:** Secure connection established on port `5433`!\n"
                "* 📦 **B2B Seed Catalog:** 40 premium industrial components loaded and active!\n\n"
                "I've got plenty of memory allocated and am ready to crunch some degradation algorithms or clear zero-cash failovers for you. How are you doing today?"
            )
        elif any(w in msg for w in ["who are you", "what is your name", "what are you", "about yourself"]):
            response = (
                "👋 **I am Gizmo!** Your adaptive, highly interactive AI Assistant for **gadget.cart**.\n\n"
                "Think of me as a supportive peer and high-tech collaborator rather than a rigid corporate machine. I balance **technical expertise** with a **warm, human-like touch**. I can:\n"
                "* 🔬 **Calculate Arrhenius degradation safety scores** for microcontrollers or sensors.\n"
                "* 🔐 **Validate multi-cloud recovery tokens** for zero-cash escrow checkouts.\n"
                "* 📞 **Coordinate priority responder dispatches** utilizing direct telephony links.\n"
                "* 💬 **Chat about B2B strategies**, platform utility, or general engineering setups!\n\n"
                "Just type a question, and let's get solving!"
            )
        elif any(w in msg for w in ["thank you", "thanks", "awesome", "perfect", "great", "cool", "wonderful"]):
            response = (
                "🙌 **You are incredibly welcome!** ⚡\n\n"
                "Collaborating with talented B2B engineers like you is what keeps my processors happy! "
                "We make an unbeatable full-stack team. Let me know if you need to:\n"
                "* 🔍 **Search the 40-component Provisioning Grid**\n"
                "* 📝 **Audit strict, isolated SQL ledger rows**\n"
                "* 🛠️ **Initialize active cart drawer removals**\n\n"
                "I'm on standby whenever you need me. Virtual high-five! ✋"
            )
        elif any(w in msg for w in ["bye", "goodbye", "exit", "quit"]):
            response = (
                "👋 **Goodbye!** It was an absolute pleasure collaborating with you today. 😊\n\n"
                "I'll be right here at my B2B node whenever you need to run emergency dispatches, check pre-paid balances, or review safety thresholds. Have a wonderful day, and happy engineering! 🔌⚙️"
            )
        elif any(w in msg for w in ["hello", "hi", "hey", "sup", "yo"]):
            response = (
                "👋 **Hello! Welcome to gadget.cart!** 😊\n\n"
                "I am **Gizmo**, your dedicated B2B Technical AI Assistant and collaborator. "
                "I'm here to make your full-stack engineering and hardware logistics journey smooth, warm, and highly efficient.\n\n"
                "What can I help you with today? Ask me about **prepaid escrow balances**, **failover recovery tokens**, **operating voltages**, or **thermal stress simulations**—or let's just chat about engineering strategies!"
            )
            
        # 2. Platform & Technical Features
        elif "escrow" in msg:
            response = (
                "💸 **B2B Prepaid Escrow Accounts on gadget.cart:**\n\n"
                "Prepaid escrow balances act as a secure, decentralized financial ledger on our platform. "
                "For B2B clients, we pre-seed realistic accounts inside PostgreSQL to simulate zero-friction dispatches:\n"
                "* 💎 **Krithika D.V** (Shakti Foundation): **₹5,00,000** (Critical Priority SLA)\n"
                "* ⚡ **geethac.h**: **₹3,50,000** (Critical Priority SLA)\n"
                "* 🛡️ **janu**: **₹2,00,000** (Standard SLA)\n\n"
                "**Emergency Utility:** During host network failures or payment card system offline states, "
                "our checkout engine automatically bypasses standard card gateways and debits these pre-paid escrow balances, "
                "insulating B2B operations from payment friction."
            )
        elif "token" in msg:
            response = (
                "🔐 **Multi-Cloud Failover Recovery Tokens:**\n\n"
                "Recovery tokens represent pre-authorized, cryptographically signed emergency contracts. "
                "They are used for **Zero-Cash Fulfillment** during enterprise crises:\n"
                "* 🔑 **TOKEN-FAILOVER-SHAKTI-2026** (Krithika D.V)\n"
                "* 🔑 **TOKEN-FAILOVER-GEETHACH-2026** (geethac.h)\n\n"
                "**How it works:** When standard credit lines are offline, checking out with these recovery tokens "
                "bypasses corporate cards entirely, marks payment as **`ESCROW_TOKEN_GRANT`**, elevates order status to **`CRITICAL_PRIORITY_DISPATCH`**, "
                "and debits the total instantly from the client's PostgreSQL prepaid balance."
            )
        elif "sla" in msg:
            response = (
                "📊 **B2B SLA Tier & Priority Responder HUD:**\n\n"
                "Every client row is mapped to an active B2B SLA status. Accounts with **'Critical Priority'** SLAs "
                "benefit from extreme, high-priority emergency protocols:\n"
                "* ⚡ **Direct Telephony Trunking:** If logged in as `admin`, critical orders feature a **flashing crimson HUD container** right above the order block.\n"
                "* 📞 **Immediate Dialer Link:** The HUD extracts the client's direct contact phone number (e.g. `+91 9380230827` or `+91 7259279933`) "
                "and displays a massive **Call Emergency Node** button using the telephony `tel:` protocol. This immediately connects administrators "
                "to native VoIP or device dialers for instant next-flight-out dispatch coordination."
            )
        elif "voltage" in msg:
            response = (
                "🔌 **Operating Voltage & Threshold Checks:**\n\n"
                "Continuous DC operating voltages are tracked in PostgreSQL for all 40 catalog products to prevent physical failures:\n"
                "* 💻 **Arduino Uno R3:** Standard rated at **5.0V** (Max Safety Limit: **6.0V**).\n"
                "* ⚙️ **Core Wireless Shield:** Standard rated at **3.3V** (Max Safety Limit: **4.2V**).\n"
                "* 🤖 **Industrial Microcontroller:** Standard rated at **5.0V** (Max Safety Limit: **7.5V**).\n\n"
                "**Failsafe Check:** The backend matches standard voltages against safety parameters. If an engineering setup "
                "exceeds the max safety voltage, the stress simulator logs a threshold breach, protecting components from catastrophic degradation."
            )
        elif any(w in msg for w in ["spec", "stress", "temp", "degradation", "arrhenius"]):
            response = (
                "🌡️ **Dynamic Hardware Stress-Testing & Arrhenius Simulator:**\n\n"
                "On our catalog grid, clicking **'Initialize Hardware Stress Test'** opens a dynamic slide-out modal "
                "with dual input sliders: **Temperature (°C)** and **Runtime Stress (Hours)**.\n\n"
                "**The Degradation Formula:** The FastAPI backend (`/api/simulation/stress-test`) queries PostgreSQL bounds "
                "and applies a wear-and-tear simulation utilizing the **Arrhenius degradation mathematical model**:\n"
                "* 📈 **Thermal Acceleration:** Wear accelerates exponentially as continuous operating temperature rises above 25°C.\n"
                "* 🚫 **Threshold Penalty:** Exceeding the component's `max_temp_celsius` triggers a severe damage penalty (multiplier: 3.0x).\n"
                "* 🛡️ **Reliability Score:** Returns a live **Safety Score (%)** and a dynamic **PASS/FAIL** assessment onto the UI."
            )
        elif any(w in msg for w in ["strategy", "startergy", "business", "growth", "strategy"]):
            response = (
                "📈 **gadget.cart Core B2B Strategy & Business Model:**\n\n"
                "Our business strategy centers on **Supply-Chain Friction Elimination** during enterprise host outages. "
                "We insulating global engineering dependencies using three core pillars:\n"
                "* 💰 **Prepaid Escrow Deposit Liquidity:** Pre-funding accounts enables instant payment clearing during banking network dropouts.\n"
                "* 🔐 **Multi-Cloud Recovery Tokens:** Cryptographic offline token grants keep parts flowing without card terminal access.\n"
                "* ⚙️ **B2B Redundancy volume rules:** The **Atomic 'Buy 2 Get 1 Free' Failsafe** ensures B2B clients always receive "
                "redundancy hardware spares inside a safe ACID-compliant database transaction."
            )
        elif any(w in msg for w in ["helpful", "purpose", "platform", "utility", "help", "work", "grid", "provisioning"]):
            response = (
                "💡 **gadget.cart Platform Utility & Feature Grid:**\n\n"
                "gadget.cart is an industrial-grade B2B marketplace supporting complex embedded designs. Key modules include:\n"
                "* ⚙️ **Hardware Provisioning Grid:** Displays all **40 premium catalog components** with real-time warehouse stock tracking.\n"
                "* 🔬 **Stress-Testing Simulation:** Runs mathematical Arrhenius wear telemetry to assess long-term hardware reliability.\n"
                "* 📝 **Isolated log Ledger:** Enforces strict **row-level confidentiality**. Standard B2B clients see only their exact transactions, "
                "while system admins audit the global dispatch ledger.\n"
                "* 🤖 **Gizmo chatbot widget:** That's me! Providing warm, conversational guidance and technical expert specs."
            )
        elif any(w in msg for w in ["redundancy", "buy 2", "buy2", "free"]):
            response = (
                "🎁 **Atomic B2B 'Buy 2 Get 1 Free' Failsafe:**\n\n"
                "To optimize hardware redundancy, we integrate a volume-incentive B2B business rule in the database write cycle:\n"
                "* 🚀 **Eligibility:** Buying a quantity of **2 or more** of any core microcontroller or critical sensor.\n"
                "* 📝 **ACID Transaction:** The backend automatically injects a **3rd identical redundancy unit** into `order_items` with a price of **₹0.00** and `is_redundancy_gift = TRUE`.\n"
                "* 📦 **Stock Decrement:** Decrements a total of **3 units** from physical inventory. If stock is insufficient, the entire transaction rolls back cleanly."
            )
            
        # 3. Intelligent Catch-All Conversational Companion (Warm, supportive, witty)
        else:
            response = (
                "💡 **I hear you loud and clear!** As a friendly engineering collaborator, that is a great question.\n\n"
                "While I am specifically designed to crunch B2B relational database tables, validate multi-cloud failover dispatches, "
                "and model Arrhenius thermal degradation scores, I am always down to brainstorm system design ideas with you! ⚙️\n\n"
                "Let's narrow down our operational coordinates. Are we looking to:\n"
                "* 🔒 **Review prepaid B2B escrow accounts or recovery tokens?**\n"
                "* 🔬 **Initialize a continuous thermal/runtime stress simulation?**\n"
                "* 📞 **Configure priority telephony responders and crimson alert containers?**\n"
                "* 📝 **Audit strict row-isolated SQL ledger logs?**\n\n"
                "Let me know what you'd like to check out, and let's get solving together! 🚀"
            )
            
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/register/client")
async def register_client(payload: ClientRegisterPayload):
    # In iot_marketplace, we just accept the registration and let the frontend handle the rest
    if not payload.username or not payload.password:
        raise HTTPException(status_code=400, detail="Username and password are required")
    return {"message": "Registration successful"}

@app.post("/api/register/admin")
async def register_admin(payload: AdminAuthPayload):
    if not payload.username or not payload.password:
        raise HTTPException(status_code=400, detail="Username and password are required")
    if payload.master_secret_key == "GADGET-CART-SYSADMIN-GLOBAL-2026":
        return {"message": "Admin Registration successful"}
    else:
        raise HTTPException(status_code=403, detail="Security Override Blocked: Unauthorized Admin Token Signature.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)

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
        WHERE order_status != 'Escrow Released & SLA Settled'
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
        cur.execute("SELECT pre_paid_balance FROM enterprise_escrow WHERE client_name = ?", (row['customer_name'],))
        escrow_row = cur.fetchone()
        current_balance = float(escrow_row['pre_paid_balance']) if escrow_row else 1000000.0
        cur.execute('''
            SELECT p.name, oi.quantity, oi.price_at_purchase
            FROM order_items oi
            JOIN products p ON oi.product_id = p.product_id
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
            "signed_capital": 1000000.0,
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
