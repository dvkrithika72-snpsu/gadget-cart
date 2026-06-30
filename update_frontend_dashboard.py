import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Step 1: Replace contractOrders state init
    old_state = """            const [contractOrders, setContractOrders] = useState(contractOrdersInitialData);
            const [selectedOrderId, setSelectedOrderId] = useState(314);"""
            
    new_state = """            const [contractOrders, setContractOrders] = useState({});
            const [selectedOrderId, setSelectedOrderId] = useState(null);

            // Fetch dynamic admin contracts
            useEffect(() => {
                if (activeRole === 'admin' && currentTab === 'history') {
                    const fetchActiveContracts = async () => {
                        try {
                            const res = await fetch(`${API_URL}/admin/active-contracts`);
                            if (res.ok) {
                                const data = await res.json();
                                setContractOrders(data);
                                setSelectedOrderId(prev => {
                                    // Make sure we select the latest order by default if nothing is selected
                                    const keys = Object.keys(data).sort((a,b) => b - a);
                                    if (keys.length > 0 && (!prev || !data[prev])) {
                                        return parseInt(keys[0]);
                                    }
                                    return prev;
                                });
                            }
                        } catch (e) {
                            console.error("Failed to load active contracts");
                        }
                    };
                    fetchActiveContracts();
                    
                    // Poll every 5 seconds for simulation of live traffic updates
                    const interval = setInterval(fetchActiveContracts, 5000);
                    return () => clearInterval(interval);
                }
            }, [activeRole, currentTab]);"""

    if old_state in content:
        content = content.replace(old_state, new_state)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully updated index.html with dynamic fetch.")
    else:
        print("Could not find the state initialization block. It might have been updated already.")

update_index_html()
