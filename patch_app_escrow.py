import re

def patch_app_py():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    old_signed = """"signed_capital": current_balance + float(row['total_amount']),"""
    new_signed = """"signed_capital": 1000000.0,\n            "remaining_escrow": current_balance,"""
    
    if old_signed in content:
        content = content.replace(old_signed, new_signed)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Patched app.py")
    else:
        print("Could not find the target string in app.py")

patch_app_py()
