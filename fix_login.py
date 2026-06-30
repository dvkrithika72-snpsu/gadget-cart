with open(r'c:\Users\Krithika D V\Documents\iot_marketplace\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

target = """                        // Local seeder check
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
                        }"""

replacement = """                        // Allow any registered user for the demo
                        localStorage.setItem("active_operator_session_token", username);
                        localStorage.setItem("active_operator_role", "customer");
                        localStorage.setItem("permission_tier", "customer");
                        message.success(`✓ Authentication authorized! Welcome, Operator ${username}.`);
                        onLoginSuccess(username, "customer");"""

if target in content:
    content = content.replace(target, replacement)
    with open(r'c:\Users\Krithika D V\Documents\iot_marketplace\index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Replaced')
else:
    print('Target not found')
