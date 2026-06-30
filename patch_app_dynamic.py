import re

def update_app_py():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Revert to dynamic signed capital
    old_code = """"signed_capital": 1000000.0,
            "remaining_escrow": current_balance,"""
    new_code = """"signed_capital": current_balance + float(row['total_amount']),"""

    if old_code in content:
        content = content.replace(old_code, new_code)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated app.py")
    else:
        print("Could not find the target string in app.py")

update_app_py()
