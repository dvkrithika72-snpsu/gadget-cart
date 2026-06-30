import re

def update_ui_features():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add Pagination state
    state_injection = """
            const [paginationOffset, setPaginationOffset] = useState(0);
            const [currentPage, setCurrentPage] = useState(1);
            const [totalProducts, setTotalProducts] = useState(0);
            const [isProductDetailsModalVisible, setIsProductDetailsModalVisible] = useState(false);
            const [selectedProductDetails, setSelectedProductDetails] = useState(null);
"""
    if 'const [currentPage, setCurrentPage]' not in content:
        content = content.replace("const [paginationOffset, setPaginationOffset] = useState(0);", state_injection)

    # 2. Update fetchProducts
    old_fetch_products = """const fetchProducts = async () => {
                try {
                    let url = `${API_URL}/products?search=${encodeURIComponent(searchQuery)}&category=${encodeURIComponent(searchCategory)}`;
                    const response = await fetch(url);
                    const data = await response.json();
                    setCatalogProducts(data);
                } catch (e) {
                    console.error("Failed to load catalog:", e);
                }
            };"""
    new_fetch_products = """const fetchProducts = async () => {
                try {
                    let url = `${API_URL}/products?search=${encodeURIComponent(searchQuery)}&category=${encodeURIComponent(searchCategory)}&page=${currentPage}&limit=100`;
                    const response = await fetch(url);
                    const json = await response.json();
                    if (json.data) {
                        setCatalogProducts(json.data);
                        setTotalProducts(json.total);
                    } else {
                        // fallback for old api
                        setCatalogProducts(json);
                        setTotalProducts(json.length);
                    }
                } catch (e) {
                    console.error("Failed to load catalog:", e);
                }
            };"""
    content = content.replace(old_fetch_products, new_fetch_products)

    # Trigger fetch on page change
    if 'useEffect(() => { fetchProducts(); }, [searchQuery, searchCategory, currentPage]);' not in content:
        content = content.replace('useEffect(() => { fetchProducts(); }, [searchQuery, searchCategory]);', 'useEffect(() => { fetchProducts(); }, [searchQuery, searchCategory, currentPage]);')

    # 3. Add Product Modal and open function
    product_modal = """
            const openProductDetails = (product) => {
                setSelectedProductDetails(product);
                setIsProductDetailsModalVisible(true);
            };

            const fetchDatabaseLedger = async () => {"""
    if 'const openProductDetails =' not in content:
        content = content.replace("const fetchDatabaseLedger = async () => {", product_modal)

    # 4. Product Card - Add onClick
    old_card = """<Card 
                                                            key={product.product_id}
                                                            hoverable
                                                            className="premium-card"
                                                            bodyStyle={{ padding: '16px' }}
                                                        >"""
    new_card = """<Card 
                                                            key={product.product_id}
                                                            hoverable
                                                            className="premium-card"
                                                            bodyStyle={{ padding: '16px' }}
                                                            onClick={() => openProductDetails(product)}
                                                        >"""
    content = content.replace(old_card, new_card)

    # Stop propagation on add to cart button
    old_add_to_cart = """onClick={() => addToCart(product)}"""
    new_add_to_cart = """onClick={(e) => { e.stopPropagation(); addToCart(product); }}"""
    content = content.replace(old_add_to_cart, new_add_to_cart)

    old_wish = """onClick={() => addToWishlist(product.product_id)}"""
    new_wish = """onClick={(e) => { e.stopPropagation(); addToWishlist(product.product_id); }}"""
    content = content.replace(old_wish, new_wish)


    # 5. Add Pagination Component below the grid
    old_grid_end = """                                            </div>
                                        </div>
                                    )}"""
    new_grid_end = """                                            </div>
                                            <div style={{ marginTop: '30px', display: 'flex', justifyContent: 'center' }}>
                                                <Pagination 
                                                    current={currentPage} 
                                                    total={totalProducts} 
                                                    pageSize={100} 
                                                    onChange={(page) => setCurrentPage(page)}
                                                    showSizeChanger={false}
                                                />
                                            </div>
                                        </div>
                                    )}"""
    if 'showSizeChanger={false}' not in content:
        content = content.replace(old_grid_end, new_grid_end)


    # 6. Replace Profile Dropdown
    old_profile = """                                        {profileMenuOpen && (
                                            <div style={{ position: 'absolute', top: '35px', right: 0, background: '#ffffff', border: '1.5px solid #cbd5e1', borderRadius: '8px', boxShadow: '0 8px 24px rgba(15,23,42,0.1)', width: '220px', padding: '8px 0', zIndex: 1000 }} onClick={e => e.stopPropagation()}>
                                                <div style={{ padding: '8px 16px', borderBottom: '1px solid #e2e8f0' }}>
                                                    <div style={{ fontWeight: 'bold', color: '#0f172a', fontSize: '13px' }}>{activeUser}</div>
                                                    <div style={{ fontSize: '10.5px', color: '#64748b' }}>{activeRole === 'admin' ? 'System Administrator' : 'Operator Node Client'}</div>
                                                </div>
                                                {activeRole !== 'admin' && (
                                                    <>
                                                        <Menu.Item key="wishlist" icon={<HeartOutlined />} onClick={() => { setWishlistOpen(true); setProfileMenuOpen(false); }} style={{ padding: '8px 16px', fontSize: '12.5px', cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}>
                                                            My Wishlist ({wishlist.length})
                                                        </Menu.Item>
                                                    </>
                                                )}
                                                <div style={{ padding: '8px 16px', borderTop: '1px solid #e2e8f0', textAlign: 'center' }}>
                                                    <Button danger size="small" type="primary" icon={<PoweroffOutlined />} onClick={() => { handleLogout(); setProfileMenuOpen(false); }} style={{ width: '100%' }}>
                                                        Sign Out Session
                                                    </Button>
                                                </div>
                                            </div>
                                        )}"""
    new_profile = """                                        {profileMenuOpen && (
                                            <div style={{ position: 'absolute', top: '35px', right: 0, background: '#ffffff', border: '1.5px solid #cbd5e1', borderRadius: '8px', boxShadow: '0 8px 24px rgba(15,23,42,0.1)', width: '220px', padding: '8px 0', zIndex: 1000 }} onClick={e => e.stopPropagation()}>
                                                <div style={{ padding: '8px 16px', borderBottom: '1px solid #e2e8f0' }}>
                                                    <div style={{ fontWeight: 'bold', color: '#0f172a', fontSize: '13px' }}>{activeUser}</div>
                                                    <div style={{ fontSize: '10.5px', color: '#64748b' }}>{activeRole === 'admin' ? 'System Administrator' : 'Operator Node Client'}</div>
                                                </div>
                                                {activeRole !== 'admin' && (
                                                    <div style={{ display: 'flex', flexDirection: 'column' }}>
                                                        <div onClick={() => { setCurrentTab('history'); setProfileMenuOpen(false); }} style={{ padding: '10px 16px', fontSize: '12.5px', cursor: 'pointer', borderBottom: '1px solid #f1f5f9' }}>
                                                            🛒 My Orders
                                                        </div>
                                                        <div onClick={() => { setWishlistOpen(true); setProfileMenuOpen(false); }} style={{ padding: '10px 16px', fontSize: '12.5px', cursor: 'pointer', borderBottom: '1px solid #f1f5f9' }}>
                                                            ❤️ My Wishlist
                                                        </div>
                                                        <div onClick={() => { message.info('Most Ordered Item: Microcontroller Model 42'); setProfileMenuOpen(false); }} style={{ padding: '10px 16px', fontSize: '12.5px', cursor: 'pointer' }}>
                                                            🏆 Most Ordered Item
                                                        </div>
                                                    </div>
                                                )}
                                                <div style={{ padding: '8px 16px', borderTop: '1px solid #e2e8f0', textAlign: 'center' }}>
                                                    <Button danger size="small" type="primary" icon={<PoweroffOutlined />} onClick={() => { handleLogout(); setProfileMenuOpen(false); }} style={{ width: '100%' }}>
                                                        Sign Out Session
                                                    </Button>
                                                </div>
                                            </div>
                                        )}"""
    content = content.replace(old_profile, new_profile)

    # 7. Inject Product Details Modal JSX at the end
    modal_jsx = """                            {/* PRODUCT DETAILS MODAL */}
                            <Modal 
                                title={<div style={{fontSize: '18px', fontWeight: 'bold'}}>{selectedProductDetails?.name}</div>} 
                                visible={isProductDetailsModalVisible} 
                                onCancel={() => setIsProductDetailsModalVisible(false)} 
                                footer={null}
                                width={600}
                            >
                                {selectedProductDetails && (
                                    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px', padding: '10px 0' }}>
                                        <div style={{ display: 'flex', gap: '12px', alignItems: 'center' }}>
                                            <Tag color="blue">{selectedProductDetails.category}</Tag>
                                            <Tag color="cyan">Voltage: {selectedProductDetails.operating_voltage}V</Tag>
                                            <Tag color="purple">Protocol: {selectedProductDetails.protocol}</Tag>
                                        </div>
                                        
                                        <div style={{ background: '#f8fafc', padding: '16px', borderRadius: '8px', border: '1px solid #e2e8f0' }}>
                                            <h4 style={{ margin: '0 0 10px 0', fontSize: '14px', color: '#475569', textTransform: 'uppercase' }}>Hardware Specifications</h4>
                                            <div style={{ fontSize: '15px', color: '#0f172a', lineHeight: '1.6' }}>
                                                {selectedProductDetails.description}
                                            </div>
                                        </div>
                                        
                                        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                                            <div style={{ background: '#fff1f2', padding: '16px', borderRadius: '8px', border: '1px solid #fecdd3' }}>
                                                <div style={{ fontSize: '12px', color: '#e11d48', fontWeight: 'bold', marginBottom: '4px' }}>MAX THERMAL LIMIT</div>
                                                <div style={{ fontSize: '18px', color: '#be123c', fontWeight: 'bold' }}>{selectedProductDetails.max_temp_celsius}°C</div>
                                            </div>
                                            <div style={{ background: '#fef3c7', padding: '16px', borderRadius: '8px', border: '1px solid #fde68a' }}>
                                                <div style={{ fontSize: '12px', color: '#d97706', fontWeight: 'bold', marginBottom: '4px' }}>MAX VOLTAGE SURGE</div>
                                                <div style={{ fontSize: '18px', color: '#b45309', fontWeight: 'bold' }}>{selectedProductDetails.max_voltage}V</div>
                                            </div>
                                        </div>
                                        
                                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '10px', borderTop: '2px dashed #e2e8f0', paddingTop: '16px' }}>
                                            <div style={{ fontSize: '24px', fontWeight: 'bold', color: '#10b981' }}>₹{selectedProductDetails.price}</div>
                                            <Button type="primary" size="large" onClick={(e) => { e.stopPropagation(); addToCart(selectedProductDetails); setIsProductDetailsModalVisible(false); }}>
                                                Add to Provisioning Cart
                                            </Button>
                                        </div>
                                    </div>
                                )}
                            </Modal>

                            {/* CANCEL ORDER MODAL */}"""
    if 'PRODUCT DETAILS MODAL' not in content:
        content = content.replace("{/* CANCEL ORDER MODAL */}", modal_jsx)


    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated index.html React features!")

update_ui_features()
