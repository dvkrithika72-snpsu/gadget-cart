import re

def update_tracking_ui():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update the Steps component to match the screenshot
    old_steps = """                                                                <div style={{ margin: '15px 0' }}>
                                                                    <Steps size="small" current={log.order_status === 'Delivered' ? 3 : log.order_status === 'Cancelled' ? 0 : 1} status={log.order_status === 'Cancelled' ? 'error' : 'process'}>
                                                                        <Steps.Step title="Ordered" />
                                                                        <Steps.Step title={log.order_status === 'Cancelled' ? 'Cancelled' : 'Processing'} />
                                                                        <Steps.Step title="Delivered" />
                                                                    </Steps>
                                                                </div>"""
                                                                
    new_steps = """                                                                <div style={{ margin: '15px 0' }}>
                                                                    <Steps 
                                                                        direction="vertical"
                                                                        size="small" 
                                                                        current={
                                                                            log.order_status === 'Delivered' ? 3 : 
                                                                            log.order_status === 'Processing' ? 1 : 
                                                                            log.order_status === 'Cancelled' ? 0 : 0
                                                                        } 
                                                                        status={log.order_status === 'Cancelled' ? 'error' : 'process'}
                                                                    >
                                                                        <Steps.Step title={<span style={{fontWeight: 'bold', color: '#1e3a8a'}}>{log.order_status === 'Cancelled' ? 'Order Cancelled' : 'Workstation Confirmed'}</span>} description="Registry saved" />
                                                                        <Steps.Step title={<span style={{fontWeight: 'bold', color: '#1e3a8a'}}>Logistics Transit Queues</span>} description="In-route warehouse docks" />
                                                                        <Steps.Step title={<span style={{fontWeight: 'bold', color: '#1e3a8a'}}>Fulfillment Arrived</span>} description="Complete node verification" />
                                                                    </Steps>
                                                                </div>"""

    if old_steps in content:
        content = content.replace(old_steps, new_steps)
        print("Updated Steps UI")
    else:
        print("Could not find old steps")

    # 2. Add polling effect for live tracking
    old_fetch_ledger = """            const fetchDatabaseLedger = async () => {"""
    
    polling_code = """
            // Live Tracking Polling Effect
            useEffect(() => {
                let interval;
                if (currentTab === 'history') {
                    // Poll immediately and then every 3 seconds
                    fetchDatabaseLedger();
                    interval = setInterval(() => {
                        fetchDatabaseLedger();
                    }, 3000);
                }
                return () => clearInterval(interval);
            }, [currentTab, activeUser]);
            
            const fetchDatabaseLedger = async () => {"""

    if 'Live Tracking Polling Effect' not in content:
        content = content.replace(old_fetch_ledger, polling_code)
        print("Injected live tracking polling")

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

update_tracking_ui()
