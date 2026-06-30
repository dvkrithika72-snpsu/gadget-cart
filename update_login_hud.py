import re

def main():
    file_path = r'c:\Users\Krithika D V\Documents\iot_marketplace\index.html'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # We need to replace the LoginHUD function completely
    loginhud_start = content.find("            // HELPER COMPONENT: Auth and login gate")
    loginhud_end = content.find("            // HELPER COMPONENT: Gizmo floating chatbot widget")
    
    if loginhud_start == -1 or loginhud_end == -1:
        print("Could not find LoginHUD boundaries.")
        return

    new_loginhud = """            // HELPER COMPONENT: Auth and login gate
            function LoginHUD({ onLoginSuccess }) {
                const [authMode, setAuthMode] = useState('client'); // 'client' or 'admin'
                const [username, setUsername] = useState('');
                const [password, setPassword] = useState('');
                const [adminSecret, setAdminSecret] = useState('');
                const [loginLoading, setLoginLoading] = useState(false);
                const [isRegistering, setIsRegistering] = useState(false);

                // Workstation password recovery bypass
                const handleForgotPassword = () => {
                    const user = prompt("🔒 WORKSTATION PASSWORD RECOVERY NODE:\\nEnter username to map credentials:");
                    if (!user) return;
                    
                    const trimmed = user.trim();
                    if (trimmed === "Krithika D.V" || trimmed === "janu" || trimmed === "geethac.h") {
                        alert(`✓ Seeded Operator Node detected!\\n\\n🔑 Primary Passkey: password123`);
                    } else {
                        alert(`❌ Username "${trimmed}" is not initialized in standard local registry pools.`);
                    }
                };

                const handleLoginSubmit = async () => {
                    if (authMode === 'client') {
                        if (!username || !password) {
                            message.error("Please enter operational username and passkey.");
                            return;
                        }
                        if (username.toLowerCase() === 'admin') {
                            message.error("Security Overrides Blocked: Please log in via secure Command Center gate.");
                            return;
                        }

                        if (isRegistering) {
                            // Register flow for client
                            setLoginLoading(true);
                            try {
                                const response = await fetch(`${API_URL}/register/client`, {
                                    method: 'POST',
                                    headers: { 'Content-Type': 'application/json' },
                                    body: JSON.stringify({ username, password })
                                });
                                if (response.ok) {
                                    message.success(`✓ Registration successful! Welcome, Operator ${username}.`);
                                    setIsRegistering(false);
                                } else {
                                    const err = await response.json();
                                    message.error(err.detail || "Registration failed.");
                                }
                            } catch (e) {
                                message.error("Network dropped during registration.");
                            } finally {
                                setLoginLoading(false);
                            }
                            return;
                        }

                        // Local seeder check
                        const isSeeded = (username === "Krithika D.V" && password === "password123") || 
                                         (username === "geethac.h" && password === "password123") || 
                                         (username === "janu" && password === "password123");
                        
                        if (isSeeded) {
                            localStorage.setItem("active_operator_session_token", username);
                            localStorage.setItem("active_operator_role", "customer");
                            localStorage.setItem("permission_tier", "customer");
                            message.success(`✓ Authentication authorized! Welcome, Operator ${username}.`);
                            onLoginSuccess(username, "customer");
                        } else {
                            message.error("🛑 Signature verification failed. Access Denied.");
                        }
                    } else {
                        if (!username || !password || !adminSecret) {
                            message.error("Please complete all Command Center passkey nodes.");
                            return;
                        }
                        
                        if (isRegistering) {
                            message.error("Admin registration is currently locked down for security.");
                            return;
                        }

                        setLoginLoading(true);
                        try {
                            const response = await fetch(`${API_URL}/admin/auth`, {
                                method: 'POST',
                                headers: { 'Content-Type': 'application/json' },
                                body: JSON.stringify({ username, password, master_secret_key: adminSecret })
                            });
                            if (response.ok) {
                                localStorage.setItem("active_operator_session_token", "admin");
                                localStorage.setItem("active_operator_role", "admin");
                                localStorage.setItem("permission_tier", "admin");
                                localStorage.setItem("admin_secret_key", adminSecret);
                                message.success("✓ ADMIN MASTER AUTHENTICATION GRANTED.");
                                onLoginSuccess("admin", "admin");
                            } else {
                                const err = await response.json();
                                message.error(err.detail || "Secret keys invalid. Access Denied.");
                            }
                        } catch (e) {
                            message.error("Network dropped during system passkey audit.");
                        } finally {
                            setLoginLoading(false);
                        }
                    }
                };

                return (
                    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: '60vh', padding: '20px' }}>
                        <Card className="premium-card" style={{ width: '420px', padding: '15px' }}>
                            <div style={{ textAlign: 'center', marginBottom: '25px' }}>
                                <h2 style={{ fontSize: '24px', fontWeight: 800, color: '#1e40af', fontFamily: "'Outfit', sans-serif" }}>
                                    gadget<span style={{ color: '#0f172a' }}>.cart</span>
                                </h2>
                                <p style={{ color: '#64748b', fontSize: '12.5px', marginTop: '4px' }}>
                                    B2B Hardware Logistics & Simulation Engine Portal
                                </p>
                            </div>

                            {/* AUTHENTICATION PORTAL SEGREGATION BUTTONS */}
                            <div style={{ display: 'flex', border: '1.5px solid #cbd5e1', borderRadius: '8px', overflow: 'hidden', marginBottom: '20px', background: '#f8fafc' }}>
                                <Button 
                                    type="text" 
                                    style={{ flex: 1, height: '40px', background: authMode === 'client' ? '#1e40af' : 'transparent', color: authMode === 'client' ? '#ffffff' : '#475569', borderRadius: 0, fontWeight: 'bold' }}
                                    onClick={() => setAuthMode('client')}
                                >
                                    🌐 Client Portal
                                </Button>
                                <Button 
                                    type="text" 
                                    style={{ flex: 1, height: '40px', background: authMode === 'admin' ? '#1e40af' : 'transparent', color: authMode === 'admin' ? '#ffffff' : '#475569', borderRadius: 0, fontWeight: 'bold' }}
                                    onClick={() => setAuthMode('admin')}
                                >
                                    🔐 Command Center
                                </Button>
                            </div>

                            <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                {authMode === 'client' ? (
                                    <>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>{isRegistering ? "New Consignee Username*" : "Consignee Username*"}</label>
                                            <Input placeholder={isRegistering ? "Choose a username" : "Enter username (try 'Krithika D.V' or 'janu')"} value={username} onChange={e => setUsername(e.target.value)} />
                                        </div>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>{isRegistering ? "New Consignee Password*" : "Consignee Password*"}</label>
                                            <Input.Password placeholder="••••••••" value={password} onChange={e => setPassword(e.target.value)} onKeyDown={e => e.key === 'Enter' && handleLoginSubmit()} />
                                        </div>
                                    </>
                                ) : (
                                    <>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>{isRegistering ? "New Admin Username*" : "Admin Command Username*"}</label>
                                            <Input placeholder="admin" value={username} onChange={e => setUsername(e.target.value)} />
                                        </div>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>{isRegistering ? "New Command Passkey*" : "Command Passkey*"}</label>
                                            <Input.Password placeholder="••••••••" value={password} onChange={e => setPassword(e.target.value)} />
                                        </div>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>Master Admin Secret Key*</label>
                                            <Input.Password placeholder="Enter GADGET-CART-SYSADMIN-GLOBAL-2026 key" value={adminSecret} onChange={e => setAdminSecret(e.target.value)} onKeyDown={e => e.key === 'Enter' && handleLoginSubmit()} />
                                        </div>
                                    </>
                                )}

                                {!isRegistering && (
                                    <span style={{ color: '#2563eb', fontSize: '12px', fontWeight: 'bold', textDecoration: 'underline', cursor: 'pointer', alignSelf: 'flex-start' }} onClick={handleForgotPassword}>
                                        Forgot password? Recovery channel
                                    </span>
                                )}

                                <Button type="primary" size="large" block loading={loginLoading} onClick={handleLoginSubmit} style={{ background: '#1e40af', borderColor: '#1e40af', fontWeight: 'bold', height: '44px', marginTop: '5px' }}>
                                    {isRegistering ? "Register Account" : "Login Operator Node"}
                                </Button>
                                
                                <div style={{ textAlign: 'center', marginTop: '10px' }}>
                                    {!isRegistering ? (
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
                                    )}
                                </div>
                            </div>
                        </Card>
                    </div>
                );
            }

"""

    content = content[:loginhud_start] + new_loginhud + content[loginhud_end:]
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print("Successfully updated LoginHUD.")

if __name__ == '__main__':
    main()
