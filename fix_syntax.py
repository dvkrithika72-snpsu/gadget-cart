import re

def fix_syntax():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The problem is that the python script that replaced the block injected literal newlines
    # inside the f-string instead of the \n escape sequence because I used `\\n` inside a multi-line python string.
    # So the f-strings look like: f"Starting {order_id}
    # "
    
    # Let's just find and replace the bad f-strings using regex or replace
    bad_string_1 = 'f"Starting {order_id}\n"'
    bad_string_2 = 'f"5s rec: {rec}\n"'
    bad_string_3 = '"Updated to Processing\n"'
    bad_string_4 = 'f"10s rec: {rec}\n"'
    bad_string_5 = '"Updated to Delivered\n"'
    bad_string_6 = 'f"Error: {e}\n"'
    
    content = content.replace(bad_string_1, 'f"Starting {order_id} "')
    content = content.replace(bad_string_2, 'f"5s rec: {rec} "')
    content = content.replace(bad_string_3, '"Updated to Processing "')
    content = content.replace(bad_string_4, 'f"10s rec: {rec} "')
    content = content.replace(bad_string_5, '"Updated to Delivered "')
    content = content.replace(bad_string_6, 'f"Error: {e} "')
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_syntax()
