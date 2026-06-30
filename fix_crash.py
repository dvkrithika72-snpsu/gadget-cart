import re

def fix_react_crash():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The issue is that contractQuantity was missing because I assumed double quotes for shipToken
    # Let's just find the useState for shipToken and append contractQuantity
    
    # Use regex to find it regardless of quote style
    pattern = re.compile(r'(const \[shipToken, setShipToken\] = useState\([\'"].*?[\'"]\);)')
    
    match = pattern.search(content)
    if match:
        original = match.group(1)
        replacement = original + '\n            const [contractQuantity, setContractQuantity] = useState(1);'
        
        # Only replace if not already there
        if 'const [contractQuantity, setContractQuantity] = useState(1);' not in content:
            content = content.replace(original, replacement)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print("Successfully injected contractQuantity state.")
        else:
            print("contractQuantity already exists.")
    else:
        print("Could not find shipToken useState.")

fix_react_crash()
