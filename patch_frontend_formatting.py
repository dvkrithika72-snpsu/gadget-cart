import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix Signed Capital
    old_signed = """₹{selectedOrderObj.signed_capital ? selectedOrderObj.signed_capital.toLocaleString('en-IN') : '0'}.00"""
    new_signed = """₹{selectedOrderObj.signed_capital ? selectedOrderObj.signed_capital.toLocaleString('en-IN', {minimumFractionDigits: 2, maximumFractionDigits: 2}) : '0.00'}"""
    
    # Fix Remaining Escrow
    old_escrow = """₹{selectedOrderObj.signed_capital ? (selectedOrderObj.signed_capital - parseFloat(selectedOrderObj.subtotal.replace(/[^\\d.]/g, ''))).toLocaleString('en-IN') : '0'}.00"""
    new_escrow = """₹{selectedOrderObj.signed_capital ? (selectedOrderObj.signed_capital - parseFloat(selectedOrderObj.subtotal.replace(/[^\\d.]/g, ''))).toLocaleString('en-IN', {minimumFractionDigits: 2, maximumFractionDigits: 2}) : '0.00'}"""

    content = content.replace(old_signed, new_signed)
    content = content.replace(old_escrow, new_escrow)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated index.html formatting")

update_index_html()
