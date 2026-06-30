import re

def main():
    file_path = r'c:\Users\Krithika D V\Documents\iot_marketplace\index.html'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    start_idx = 1800 # 0-indexed, so line 1801
    end_idx = 2159   # 0-indexed, so line 2160 (exclusive)
    
    # We want to extract lines[1800:2159]
    extracted = lines[start_idx:end_idx]
    
    # Remove those lines
    new_lines = lines[:start_idx] + lines[end_idx:]
    
    # Now we need to insert the extracted lines AFTER the `App` component.
    # The `App` component ends around line 2160 (which is now index 2160 - 359 = 1801).
    # Let's find the `}` that closes `App`.
    # It was at line 2160 in the original file, which is `        }\n`
    
    # In the new_lines array, let's find the line that is exactly `        }\n` and is followed by `        // MOUNT APP INTO ROOT div Node`
    
    insert_idx = -1
    for i, line in enumerate(new_lines):
        if 'MOUNT APP INTO ROOT div Node' in line:
            insert_idx = i - 1 # before this line is the `}`
            break
            
    if insert_idx != -1:
        # Insert the extracted lines right after the closing `}` of App
        new_lines.insert(insert_idx + 1, '\n')
        for e_line in reversed(extracted):
            new_lines.insert(insert_idx + 1, e_line)
            
        with open(file_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print("Successfully refactored components outside App.")
    else:
        print("Could not find insertion point.")

if __name__ == '__main__':
    main()
