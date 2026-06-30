import os

file_path = r'c:\Users\Krithika D V\Documents\iot_marketplace\app.py'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add Pydantic model for Register
register_model = """
class ClientRegisterPayload(BaseModel):
    username: str
    password: str
"""

if "class ClientRegisterPayload" not in content:
    content = content.replace("class AdminAuthPayload(BaseModel):", register_model + "\nclass AdminAuthPayload(BaseModel):")

# Add endpoint
register_endpoint = """
@app.post("/api/register/client")
async def register_client(payload: ClientRegisterPayload):
    # In iot_marketplace, we just accept the registration and let the frontend handle the rest
    if not payload.username or not payload.password:
        raise HTTPException(status_code=400, detail="Username and password are required")
    return {"message": "Registration successful"}
"""

if "@app.post(\"/api/register/client\")" not in content:
    # insert before if __name__ == "__main__":
    content = content.replace("if __name__ == \"__main__\":", register_endpoint + "\nif __name__ == \"__main__\":")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
    
print("Successfully added register endpoint to iot_marketplace")
