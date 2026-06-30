import re

def fix_order_api():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The broken block looks like this:
    broken_block = """@app.post("/api/orders")

async def simulate_order_tracking(order_id: int):"""

    fixed_block = """async def simulate_order_tracking(order_id: int):"""

    # We need to replace the broken block with just the function def,
    # and then add the decorator BACK above atomic_checkout_service.

    if broken_block in content:
        content = content.replace(broken_block, fixed_block)
        
        # Now find where atomic_checkout_service is and put the decorator above it.
        target = "def atomic_checkout_service("
        decorator = '@app.post("/api/orders")\n'
        
        content = content.replace(target, decorator + target)
        
        # Also need to fix the background tasks signature in atomic_checkout_service if it's missing or broken.
        sig_old = "def atomic_checkout_service(payload: OrderPayload):"
        sig_new = "def atomic_checkout_service(payload: OrderPayload, background_tasks: BackgroundTasks):"
        content = content.replace(sig_old, sig_new)
        
        # Ensure we don't accidentally duplicate decorators
        content = content.replace('@app.post("/api/orders")\n@app.post("/api/orders")', '@app.post("/api/orders")')
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Fixed endpoint decorator bug in app.py!")
    else:
        print("Could not find broken block in app.py")

fix_order_api()
