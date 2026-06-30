import re

def update_catalog_endpoint():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_endpoint = """@app.get("/api/products")
def catalog_discovery_service(search: Optional[str] = None, category: Optional[str] = None):
    try:
        conn = get_db_connection()
        conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))
        cur = conn.cursor()
        query = \"\"\"
            SELECT p.product_id, p.name, p.category, p.operating_voltage, p.protocol, p.description, 
                   i.price, i.stock_count, ht.max_temp_celsius, ht.max_voltage
            FROM products p
            JOIN inventory i ON p.product_id = i.product_id
            JOIN hardware_thresholds ht ON p.product_id = ht.product_id
            WHERE 1=1
        \"\"\"
        params = []
        if search:
            query += " AND (p.name LIKE ? OR p.category LIKE ? OR p.description LIKE ?)"
            params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])
        if category and category != "all":
            query += " AND p.category = ?"
            params.append(category)
        query += " ORDER BY p.product_id ASC;"
        cur.execute(query, params)
        catalog = cur.fetchall()
        cur.close()
        conn.close()
        return catalog
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))"""

    new_endpoint = """@app.get("/api/products")
def catalog_discovery_service(search: Optional[str] = None, category: Optional[str] = None, page: int = 1, limit: int = 100):
    try:
        conn = get_db_connection()
        conn.row_factory = lambda c, r: dict(zip([col[0] for col in c.description], r))
        cur = conn.cursor()
        
        # Base queries
        count_query = "SELECT COUNT(*) as total FROM products p JOIN inventory i ON p.product_id = i.product_id WHERE 1=1"
        data_query = \"\"\"
            SELECT p.product_id, p.name, p.category, p.operating_voltage, p.protocol, p.description, 
                   i.price, i.stock_count, ht.max_temp_celsius, ht.max_voltage
            FROM products p
            JOIN inventory i ON p.product_id = i.product_id
            JOIN hardware_thresholds ht ON p.product_id = ht.product_id
            WHERE 1=1
        \"\"\"
        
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
        raise HTTPException(status_code=500, detail=str(e))"""

    if old_endpoint in content:
        content = content.replace(old_endpoint, new_endpoint)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated catalog_discovery_service successfully!")
    else:
        print("Could not find old endpoint to replace.")

update_catalog_endpoint()
