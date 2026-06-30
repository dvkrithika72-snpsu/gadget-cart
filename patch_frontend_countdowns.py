import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Step 1: Update the fetch block to set countdowns
    old_fetch = """                                setContractOrders(data);
                                setSelectedOrderId(prev => {"""
                                
    new_fetch = """                                setContractOrders(data);
                                setCountdowns(prevCountdowns => {
                                    const nextCountdowns = { ...prevCountdowns };
                                    Object.keys(data).forEach(k => {
                                        if (nextCountdowns[k] === undefined) {
                                            nextCountdowns[k] = 10800; // 3 hours in seconds
                                        }
                                    });
                                    return nextCountdowns;
                                });
                                setSelectedOrderId(prev => {"""

    if old_fetch in content:
        content = content.replace(old_fetch, new_fetch)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully updated index.html fetch hook with dynamic countdowns.")
    else:
        print("Could not find the fetch block. It might have been updated already.")

update_index_html()
