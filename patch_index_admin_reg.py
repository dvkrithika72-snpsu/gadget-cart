import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Revert the hide toggle for admins
    old_toggle = """                                    {authMode === 'admin' ? null : !isRegistering ? (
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
                                    
    new_toggle = """                                    {!isRegistering ? (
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

    # 2. Add the API call for admin registration
    old_admin_auth = """                        if (isRegistering) {
                            // Browser cache workaround: if they are stuck in register mode visually, 
                            // we just proceed with the login flow silently since admins can't register anyway.
                            console.log("Cached UI overriding isRegistering for admin.");
                        }

                        setLoginLoading(true);
                        try {
                            const response = await fetch(`${API_URL}/admin/auth`, {"""
                            
    new_admin_auth = """                        if (isRegistering) {
                            setLoginLoading(true);
                            try {
                                const response = await fetch(`${API_URL}/register/admin`, {
                                    method: 'POST',
                                    headers: { 'Content-Type': 'application/json' },
                                    body: JSON.stringify({ username, password, master_secret_key: adminSecret })
                                });
                                if (response.ok) {
                                    message.success(`✓ Admin Registration successful! Welcome, Operator ${username}.`);
                                    setIsRegistering(false); // Switch to login view
                                } else {
                                    const err = await response.json();
                                    message.error(err.detail || "Registration failed.");
                                }
                            } catch (e) {
                                message.error("Network dropped.");
                            } finally {
                                setLoginLoading(false);
                            }
                            return;
                        }

                        setLoginLoading(true);
                        try {
                            const response = await fetch(`${API_URL}/admin/auth`, {"""

    if old_toggle in content and old_admin_auth in content:
        content = content.replace(old_toggle, new_toggle)
        content = content.replace(old_admin_auth, new_admin_auth)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated index.html")
    else:
        print("Could not find blocks in index.html")

update_index_html()
