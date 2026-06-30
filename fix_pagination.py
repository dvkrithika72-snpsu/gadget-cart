import re

def fix_pagination():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find loadProducts function and replace it
    old_load = """            const loadProducts = async (search = searchQuery, category = searchCategory) => {
                try {
                    const res = await fetch(`${API_URL}/products?search=${search}&category=${category}`);
                    if (res.ok) {
                        const data = await res.json();
                        setCatalogProducts(data);
                    }
                } catch (e) {
                    console.error("Products catalog loading failed:", e);
                }
            };"""
            
    new_load = """            const loadProducts = async (search = searchQuery, category = searchCategory, page = currentPage) => {
                try {
                    const res = await fetch(`${API_URL}/products?search=${encodeURIComponent(search)}&category=${encodeURIComponent(category)}&page=${page}&limit=100`);
                    if (res.ok) {
                        const json = await res.json();
                        if (json.data) {
                            setCatalogProducts(json.data);
                            setTotalProducts(json.total);
                        } else {
                            setCatalogProducts(json);
                            setTotalProducts(json.length);
                        }
                    }
                } catch (e) {
                    console.error("Products catalog loading failed:", e);
                }
            };

            // Trigger load when page changes
            useEffect(() => {
                loadProducts(searchQuery, searchCategory, currentPage);
            }, [searchQuery, searchCategory, currentPage]);
"""

    if old_load in content:
        content = content.replace(old_load, new_load)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Fixed loadProducts correctly.")
    else:
        print("Could not find old loadProducts")

fix_pagination()
