files = [
    r'c:\Users\Krithika D V\Documents\iot_marketplace\app.py',
    r'c:\Users\Krithika D V\Desktop\gadget_cart_v2\app.py'
]
code_to_add = '\n\nif __name__ == "__main__":\n    import uvicorn\n    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)\n'

for fpath in files:
    try:
        with open(fpath, 'a', encoding='utf-8') as f:
            f.write(code_to_add)
        print(f'Updated {fpath}')
    except Exception as e:
        print(f'Error updating {fpath}: {e}')

init_files = [
    r'c:\Users\Krithika D V\Documents\iot_marketplace\init_db.py',
    r'c:\Users\Krithika D V\Desktop\gadget_cart_v2\init_db.py'
]
init_code_to_add = '\n    input("Press Enter to exit...")\n'

for fpath in init_files:
    try:
        with open(fpath, 'a', encoding='utf-8') as f:
            f.write(init_code_to_add)
        print(f'Updated {fpath}')
    except Exception as e:
        print(f'Error updating {fpath}: {e}')
