import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_calc = """₹{selectedOrderObj.remaining_escrow !== undefined ? selectedOrderObj.remaining_escrow.toLocaleString('en-IN') : '0'}.00"""
    new_calc = """₹{selectedOrderObj.signed_capital ? (selectedOrderObj.signed_capital - parseFloat(selectedOrderObj.subtotal.replace(/[^\\d.]/g, ''))).toLocaleString('en-IN') : '0'}.00"""

    if old_calc in content:
        content = content.replace(old_calc, new_calc)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated index.html frontend deduction math")
    else:
        print("Could not find the target string in index.html")

update_index_html()
