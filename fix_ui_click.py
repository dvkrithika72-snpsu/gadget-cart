import re

def fix_index():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the Card in the catalog
    old_card = """<Card 
                                                                className="premium-card catalog-card" 
                                                                style={{ padding: '0px', height: '100%', overflow: 'hidden' }}
                                                                bodyStyle={{ display: 'flex', flexDirection: 'column', height: '100%', padding: '16px', justify: 'space-between' }}
                                                            >"""
                                                            
    new_card = """<Card 
                                                                className="premium-card catalog-card" 
                                                                style={{ padding: '0px', height: '100%', overflow: 'hidden', cursor: 'pointer' }}
                                                                bodyStyle={{ display: 'flex', flexDirection: 'column', height: '100%', padding: '16px', justify: 'space-between' }}
                                                                onClick={() => openProductDetails(product)}
                                                            >"""

    if old_card in content:
        content = content.replace(old_card, new_card)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Fixed index.html Card click!")
    else:
        print("Could not find the card to replace")

fix_index()
