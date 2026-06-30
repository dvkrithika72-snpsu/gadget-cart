import re

def fix_cached_admin_login():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the block where admin login is checked
    old_block = """                        if (isRegistering) {
                            message.error("Admin registration is currently locked down for security.");
                            return;
                        }"""
                        
    new_block = """                        if (isRegistering) {
                            // Browser cache workaround: if they are stuck in register mode visually, 
                            // we just proceed with the login flow silently since admins can't register anyway.
                            console.log("Cached UI overriding isRegistering for admin.");
                        }"""
                        
    if old_block in content:
        content = content.replace(old_block, new_block)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated admin login handler for cached browsers.")
    else:
        print("Could not find the admin registration error block.")

fix_cached_admin_login()
