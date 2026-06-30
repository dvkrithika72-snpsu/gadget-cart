import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Clear initialAuditLogs
    old_audit_logs = """        // Standard Session Audit Seed Data
        const initialAuditLogs = [
            { id: 1, type: "success", text: "[2026-05-25 15:34:02] - User 'apex_procure_01' authenticated via Session ID #SES-9942 from IP 106.51.102.44 (Bengaluru) -> Placed Emergency Order #GC-314 (DC Motors x5) -> Automated Escrow Verified." },
            { id: 2, type: "warning", text: "[2026-05-25 15:35:10] - [System Auto-Route] - Optimal vendor mapping loop executed for Client Node 'Apex Corp.'. Selected vendor: 'Sri Mathaji Electrical Hardware' -> Courier dispatch active." },
            { id: 3, type: "success", text: "[2026-05-25 16:10:15] - User 'shakti_research_lead' authenticated via Session ID #SES-8821 from IP 117.198.8.129 (Bengaluru) -> Placed Emergency Order #GC-315 (Actuator Relays x10) -> Automated Escrow Verified." },
            { id: 4, type: "success", text: "[2026-05-25 16:45:50] - User 'janu_ops_mgr' authenticated via Session ID #SES-7734 from IP 106.51.88.93 (Bengaluru) -> Placed Emergency Order #GC-316 (LoRa RF Transceiver x8) -> Automated Escrow Verified." },
            { id: 5, type: "warning", text: "[2026-05-25 16:46:20] - [System Auto-Route] - Optimal vendor mapping loop executed for Client Node 'Janu Tech Hub'. Selected vendor: 'Bangalore Waveguide Docks' -> Courier dispatch active." },
            { id: 6, type: "success", text: "[2026-05-25 17:15:30] - User 'geetha_dev_03' authenticated via Session ID #SES-6651 from IP 117.198.45.210 (Bengaluru) -> Placed Emergency Order #GC-317 (MCU Board Shield x4) -> Automated Escrow Verified." },
            { id: 7, type: "warning", text: "[2026-05-25 17:16:05] - [System Auto-Route] - Optimal vendor mapping loop executed for Client Node 'Geetha Electronics'. Selected vendor: 'Precision Silicon Systems' -> Courier dispatch active." }
        ];"""
    
    new_audit_logs = """        // Standard Session Audit Seed Data
        const initialAuditLogs = [];"""

    # Update Dynamic Order Simulation
    old_sim_arrays = """                        const clientNodes = ["Apex Corp.", "Shakti Peenya Lab", "Janu Tech Hub", "Geetha Electronics"];
                        const users = ["apex_procure_01", "shakti_research_lead", "janu_ops_mgr", "geetha_dev_03"];
                        const ips = ["106.51.102.44", "117.198.8.129", "106.51.88.93", "117.198.45.210"];"""
    
    new_sim_arrays = """                        const clientNodes = ["Krithi Enterprise"];
                        const users = ["Krithi"];
                        const ips = ["192.168.1.105"];"""

    if old_audit_logs in content and old_sim_arrays in content:
        content = content.replace(old_audit_logs, new_audit_logs)
        content = content.replace(old_sim_arrays, new_sim_arrays)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully updated index.html to remove mock data and fix simulation")
    else:
        print("Could not find targets in index.html")

update_index_html()
