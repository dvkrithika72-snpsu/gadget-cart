import re

def patch_app_py():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update /api/admin/auth to allow any username/password as long as secret is right
    old_admin_auth = """@app.post("/api/admin/auth")
def admin_auth_service(payload: AdminAuthPayload):
    # 🌟 FIXED: Clean validation block directly acknowledging your custom secret passkey inputs
    if payload.username == "admin" and payload.password == "admin":
        if payload.master_secret_key == "GADGET-CART-SYSADMIN-GLOBAL-2026":
            return {"status": "authorized", "token": "GADGET-CART-SYSADMIN-GLOBAL-2026"}
        else:
            raise HTTPException(
                status_code=403,
                detail="Security Override Blocked: Unauthorized Admin Token Signature."
            )
    else:
        raise HTTPException(
            status_code=401,
            detail="Security Passcode Invalid. Admin access blocked."
        )"""

    new_admin_auth = """@app.post("/api/admin/auth")
def admin_auth_service(payload: AdminAuthPayload):
    # Accept any registered admin username/password for demo purposes
    if payload.master_secret_key == "GADGET-CART-SYSADMIN-GLOBAL-2026":
        return {"status": "authorized", "token": "GADGET-CART-SYSADMIN-GLOBAL-2026"}
    else:
        raise HTTPException(
            status_code=403,
            detail="Security Override Blocked: Unauthorized Admin Token Signature."
        )"""

    # 2. Add /api/register/admin
    old_client_reg = """@app.post("/api/register/client")
async def register_client(payload: ClientRegisterPayload):
    # In iot_marketplace, we just accept the registration and let the frontend handle the rest
    if not payload.username or not payload.password:
        raise HTTPException(status_code=400, detail="Username and password are required")
    return {"message": "Registration successful"}"""

    new_client_reg = """@app.post("/api/register/client")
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
        raise HTTPException(status_code=403, detail="Security Override Blocked: Unauthorized Admin Token Signature.")"""

    content = content.replace(old_admin_auth, new_admin_auth)
    content = content.replace(old_client_reg, new_client_reg)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated app.py")

patch_app_py()
