import re

def fix_admin_registration_ui():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update the Command Center button to also set isRegistering(false)
    old_admin_btn = "onClick={() => setAuthMode('admin')}"
    new_admin_btn = "onClick={() => { setAuthMode('admin'); setIsRegistering(false); }}"
    
    if old_admin_btn in content:
        content = content.replace(old_admin_btn, new_admin_btn)
        print("Updated Command Center button click handler")

    # 2. Hide the register toggle when authMode is admin
    old_toggle = """                                    {!isRegistering ? (
                                        <span 
                                            style={{ color: '#ef4444', fontSize: '12.5px', fontWeight: 'bold', textDecoration: 'underline', cursor: 'pointer' }} 
                                            onClick={() => setIsRegistering(true)}
                                        >
                                            NEW USER? REGISTER NOW
                                        </span>
                                    ) : (
                                        <span 
                                            style={{ color: '#64748b', fontSize: '12px', fontWeight: 'bold', textDecoration: 'underline', cursor: 'pointer' }} 
                                            onClick={() => setIsRegistering(false)}
                                        >
                                            ALREADY HAVE AN ACCOUNT? LOGIN
                                        </span>
                                    )}"""
                                    
    new_toggle = """                                    {authMode === 'admin' ? null : !isRegistering ? (
                                        <span 
                                            style={{ color: '#ef4444', fontSize: '12.5px', fontWeight: 'bold', textDecoration: 'underline', cursor: 'pointer' }} 
                                            onClick={() => setIsRegistering(true)}
                                        >
                                            NEW USER? REGISTER NOW
                                        </span>
                                    ) : (
                                        <span 
                                            style={{ color: '#64748b', fontSize: '12px', fontWeight: 'bold', textDecoration: 'underline', cursor: 'pointer' }} 
                                            onClick={() => setIsRegistering(false)}
                                        >
                                            ALREADY HAVE AN ACCOUNT? LOGIN
                                        </span>
                                    )}"""

    if old_toggle in content:
        content = content.replace(old_toggle, new_toggle)
        print("Hid registration toggle for admins")
    else:
        print("Could not find the registration toggle block")
        
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_admin_registration_ui()
