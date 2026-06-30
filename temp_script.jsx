
        // Extracted variables from React and AntD UMD library
        const { useState, useEffect, useRef } = React;
        const { 
            ConfigProvider, Layout, Menu, Table, Card, Button, Input, Select, 
            Badge, Steps, Statistic, Progress, Modal, Radio, Rate, 
            Tooltip, Tag, message, FloatButton, Drawer, Switch, Typography, notification
        } = antd;
        const { Header, Content, Footer, Sider } = Layout;
        const { 
            CompassOutlined, ShoppingCartOutlined, HeartOutlined, AlertOutlined, 
            ReloadOutlined, CheckOutlined, CloseOutlined, StarOutlined, BellOutlined, 
            AimOutlined, HistoryOutlined, PoweroffOutlined, UserOutlined, SearchOutlined,
            DashboardOutlined, CheckCircleOutlined, ThunderboltOutlined, LockOutlined,
            GlobalOutlined, InfoCircleOutlined, MessageOutlined, PhoneOutlined, SafetyCertificateOutlined
        } = window.icons || {};

        const API_URL = 'http://127.0.0.1:8000/api';

        // Core Contract Orders Baseline
        const contractOrdersInitialData = {
            314: {
                client: "Apex Corp.",
                asset: "DC Motors x5",
                subtotal: "₹12,500.00",
                signed_capital: 150000,
                item_text: "5x DC Motors @ ₹2,500.00 each",
                shortageText: "⚠️ LOCAL SUPPLY SHORTAGE: Local hubs depleted. Sourcing verification loop engaged.",
                hubs: [
                    { id: "hub-a", name: "Sri Mathaji Electrical Hardware & Co.", distance: "4.2 km (~18 mins)", leg1_dist: "10.8 km", leg1_time: "28 mins", leg2_dist: "4.2 km", leg2_time: "18 mins", total_time: "46 mins", stock: "5 units available", status: "In Stock", badgeClass: "success", selected: true, cx: 110, cy: 75, photo: "mathaji_electricals.png" },
                    { id: "hub-b", name: "Balaji Electronics Hub", distance: "6.1 km (~25 mins)", leg1_dist: "14.5 km", leg1_time: "38 mins", leg2_dist: "6.1 km", leg2_time: "25 mins", total_time: "63 mins", stock: "3 units available", status: "Partial", badgeClass: "warning", selected: true, cx: 220, cy: 120, photo: "balaji_electronics.png" },
                    { id: "hub-c", name: "S.P. Road Power Tools", distance: "7.8 km (~32 mins)", leg1_dist: "11.2 km", leg1_time: "30 mins", leg2_dist: "7.8 km", leg2_time: "32 mins", total_time: "62 mins", stock: "2 units available", status: "Partial", badgeClass: "warning", selected: false, cx: 120, cy: 135, photo: "sp_power_tools.png" }
                ],
                clientPin: { name: "Apex Warehouse", cx: 150, cy: 110 }
            },
            315: {
                client: "Shakti Peenya Lab",
                asset: "Actuator Relays x10",
                subtotal: "₹9,000.00",
                signed_capital: 200000,
                item_text: "10x Actuator Relays @ ₹900.00 each",
                shortageText: "⚠️ LOCAL SUPPLY SHORTAGE: Peenya warehouse depleted. Routing multi-source dispatches.",
                hubs: [
                    { id: "hub-a", name: "Peenya Industrial Power Co.", distance: "3.1 km (~12 mins)", leg1_dist: "4.8 km", leg1_time: "12 mins", leg2_dist: "3.1 km", leg2_time: "12 mins", total_time: "24 mins", stock: "6 units available", status: "Partial", badgeClass: "warning", selected: true, cx: 80, cy: 50, photo: "sp_power_tools.png" },
                    { id: "hub-b", name: "Vibrant Wireless & Relays", distance: "5.2 km (~22 mins)", leg1_dist: "9.5 km", leg1_time: "25 mins", leg2_dist: "5.2 km", leg2_time: "22 mins", total_time: "47 mins", stock: "4 units available", status: "Partial", badgeClass: "warning", selected: true, cx: 160, cy: 70, photo: "balaji_electronics.png" },
                    { id: "hub-c", name: "Kovai Actuator Depot", distance: "8.5 km (~38 mins)", leg1_dist: "11.8 km", leg1_time: "32 mins", leg2_dist: "8.5 km", leg2_time: "38 mins", total_time: "70 mins", stock: "5 units available", status: "In Stock", badgeClass: "success", selected: false, cx: 210, cy: 90, photo: "sp_power_tools.png" }
                ],
                clientPin: { name: "Shakti Peenya HQ", cx: 140, cy: 115 }
            },
            316: {
                client: "Janu Tech Hub",
                asset: "LoRa RF Transceiver x8",
                subtotal: "₹14,400.00",
                signed_capital: 180000,
                item_text: "8x LoRa RF Transceivers @ ₹1,800.00 each",
                shortageText: "⚠️ LOCAL SUPPLY SHORTAGE: Koramangala Hub depleted. Routing emergency multi-source dispatches.",
                hubs: [
                    { id: "hub-a", name: "Bangalore Waveguide Docks", distance: "2.5 km (~10 mins)", leg1_dist: "13.2 km", leg1_time: "35 mins", leg2_dist: "2.5 km", leg2_time: "10 mins", total_time: "45 mins", stock: "4 units available", status: "Partial", badgeClass: "warning", selected: true, cx: 190, cy: 60, photo: "balaji_electronics.png" },
                    { id: "hub-b", name: "Sangeetha B2B Telecom", distance: "4.8 km (~19 mins)", leg1_dist: "15.1 km", leg1_time: "40 mins", leg2_dist: "4.8 km", leg2_time: "19 mins", total_time: "59 mins", stock: "5 units available", status: "In Stock", badgeClass: "success", selected: true, cx: 240, cy: 80, photo: "balaji_electronics.png" },
                    { id: "hub-c", name: "Koramangala Microwave Lab", distance: "9.1 km (~42 mins)", leg1_dist: "12.8 km", leg1_time: "34 mins", leg2_dist: "9.1 km", leg2_time: "42 mins", total_time: "76 mins", stock: "2 units available", status: "Partial", badgeClass: "warning", selected: false, cx: 170, cy: 140, photo: "mathaji_electricals.png" }
                ],
                clientPin: { name: "Janu Tech Lab", cx: 150, cy: 110 }
            },
            317: {
                client: "Geetha Electronics",
                asset: "MCU Board Shield x4",
                subtotal: "₹4,800.00",
                signed_capital: 100000,
                item_text: "4x MCU Board Shields @ ₹1,200.00 each",
                shortageText: "⚠️ LOCAL SUPPLY SHORTAGE: Whitefield Warehouse depleted. Sourcing verified vendor stock.",
                hubs: [
                    { id: "hub-a", name: "Precision Silicon Systems", distance: "1.8 km (~7 mins)", leg1_dist: "18.2 km", leg1_time: "45 mins", leg2_dist: "1.8 km", leg2_time: "7 mins", total_time: "52 mins", stock: "4 units available", status: "In Stock", badgeClass: "success", selected: true, cx: 200, cy: 120, photo: "balaji_electronics.png" },
                    { id: "hub-b", name: "Mysore Embedded Depot", distance: "6.5 km (~28 mins)", leg1_dist: "22.0 km", leg1_time: "55 mins", leg2_dist: "6.5 km", leg2_time: "28 mins", total_time: "83 mins", stock: "2 units available", status: "Partial", badgeClass: "warning", selected: false, cx: 250, cy: 50, photo: "sp_power_tools.png" }
                ],
                clientPin: { name: "Geetha Workstation", cx: 180, cy: 100 }
            }
        };

        // Standard Session Audit Seed Data
        const initialAuditLogs = [
            { id: 1, type: "success", text: "[2026-05-25 15:34:02] - User 'apex_procure_01' authenticated via Session ID #SES-9942 from IP 106.51.102.44 (Bengaluru) -> Placed Emergency Order #GC-314 (DC Motors x5) -> Automated Escrow Verified." },
            { id: 2, type: "warning", text: "[2026-05-25 15:35:10] - [System Auto-Route] - Optimal vendor mapping loop executed for Client Node 'Apex Corp.'. Selected vendor: 'Sri Mathaji Electrical Hardware' -> Courier dispatch active." },
            { id: 3, type: "success", text: "[2026-05-25 16:10:15] - User 'shakti_research_lead' authenticated via Session ID #SES-8821 from IP 117.198.8.129 (Bengaluru) -> Placed Emergency Order #GC-315 (Actuator Relays x10) -> Automated Escrow Verified." },
            { id: 4, type: "success", text: "[2026-05-25 16:45:50] - User 'janu_ops_mgr' authenticated via Session ID #SES-7734 from IP 106.51.88.93 (Bengaluru) -> Placed Emergency Order #GC-316 (LoRa RF Transceiver x8) -> Automated Escrow Verified." },
            { id: 5, type: "warning", text: "[2026-05-25 16:46:20] - [System Auto-Route] - Optimal vendor mapping loop executed for Client Node 'Janu Tech Hub'. Selected vendor: 'Bangalore Waveguide Docks' -> Courier dispatch active." },
            { id: 6, type: "success", text: "[2026-05-25 17:15:30] - User 'geetha_dev_03' authenticated via Session ID #SES-6651 from IP 117.198.45.210 (Bengaluru) -> Placed Emergency Order #GC-317 (MCU Board Shield x4) -> Automated Escrow Verified." },
            { id: 7, type: "warning", text: "[2026-05-25 17:16:05] - [System Auto-Route] - Optimal vendor mapping loop executed for Client Node 'Geetha Electronics'. Selected vendor: 'Precision Silicon Systems' -> Courier dispatch active." }
        ];

        // MAIN REACT COMPONENT APP
        function App() {
            const [activeUser, setActiveUser] = useState(null);
            const [activeRole, setActiveRole] = useState(null); // 'customer' or 'admin'
            const [currentTab, setCurrentTab] = useState('catalog'); // 'catalog', 'checkout', 'success', 'history', 'ledger'
            const [basket, setBasket] = useState({});
            const [wishlist, setWishlist] = useState([]);
            const [catalogProducts, setCatalogProducts] = useState([]);
            const [searchQuery, setSearchQuery] = useState('');
            const [searchCategory, setSearchCategory] = useState('all');
            const [paginationOffset, setPaginationOffset] = useState(0);
            
            // Drawer states
            const [cartOpen, setCartOpen] = useState(false);
            const [wishlistOpen, setWishlistOpen] = useState(false);
            
            // Stress test modal
            const [stressModalOpen, setStressModalOpen] = useState(false);
            const [selectedStressProduct, setSelectedStressProduct] = useState(null);
            const [stressTemp, setStressTemp] = useState(25);
            const [stressHours, setStressHours] = useState(100);
            const [stressResult, setStressResult] = useState(null);
            const [stressLoading, setStressLoading] = useState(false);

            // Checkout state
            const [shipName, setShipName] = useState('');
            const [shipAddress, setShipAddress] = useState('');
            const [paymentMethod, setPaymentMethod] = useState('Credit Card');
            const [shipCard, setShipCard] = useState('');
            const [shipToken, setShipToken] = useState('');
            const [successMsg, setSuccessMsg] = useState('');

            // Admin Dashboard Local States
            const [contractOrders, setContractOrders] = useState(contractOrdersInitialData);
            const [selectedOrderId, setSelectedOrderId] = useState(314);
            const [selectedHubId, setSelectedHubId] = useState('hub-a');
            const [radarActive, setRadarActive] = useState(false);
            const [dispatchProgress, setDispatchProgress] = useState(0); // 0 = Authenticated, 1 = Escrow, 2 = API Ping, 3 = Active
            const [auditLogs, setAuditLogs] = useState(initialAuditLogs);
            
            // SLA countdowns state
            const [countdowns, setCountdowns] = useState({
                314: 5661,
                315: 2710,
                316: 10842,
                317: 1805
            });

            // PostgreSQL DB Ledger data state
            const [databaseLedgerLogs, setDatabaseLedgerLogs] = useState([]);
            const [ledgerFilter, setLedgerFilter] = useState('all'); // 'all', 'contract', 'routine'

            // Profile Dropdown
            const [profileMenuOpen, setProfileMenuOpen] = useState(false);

            // Sync User Session
            useEffect(() => {
                const token = localStorage.getItem("active_operator_session_token");
                const role = localStorage.getItem("active_operator_role");
                if (token && role) {
                    setActiveUser(token);
                    setActiveRole(role);
                    setShipName(token);
                    syncAddressForSeededUser(token);
                    if (role === 'admin') {
                        setCurrentTab('history'); // history holds admin command dashboard / ledger
                    } else {
                        setCurrentTab('catalog');
                        loadProducts();
                    }
                }
            }, []);

            // Products catalog loader
            const loadProducts = async (search = searchQuery, category = searchCategory) => {
                try {
                    const res = await fetch(`${API_URL}/products?search=${search}&category=${category}`);
                    if (res.ok) {
                        const data = await res.json();
                        setCatalogProducts(data);
                    }
                } catch (e) {
                    console.error("Products catalog loading failed:", e);
                }
            };

            const syncAddressForSeededUser = (user) => {
                if (user === "Krithika D.V") setShipAddress("Shakti Foundation HQ, Block C, Innovation Hub, Chennai, India");
                else if (user === "geethac.h") setShipAddress("Block 4, Technopolis Suite, Chennai, India");
                else if (user === "janu") setShipAddress("Apartment 14B, Tech Park residency, Bangalore, India");
            };

            // SLA Countdown Tick - Fixed crashing return statement logic
            useEffect(() => {
                const interval = setInterval(() => {
                    setCountdowns(prev => {
                        const updated = {};
                        Object.keys(prev).forEach(orderId => {
                            if (prev[orderId] > 0) {
                                updated[orderId] = prev[orderId] - 1;
                            } else {
                                updated[orderId] = 0;
                            }
                        });
                        return updated;
                    });
                }, 1000);
                return () => clearInterval(interval);
            }, []);

            // Dynamic Order Simulation (adds a simulated login/dispatch notification to ledger)
            useEffect(() => {
                const simulationTimer = setInterval(() => {
                    if (activeRole === 'admin') {
                        const clientNodes = ["Apex Corp.", "Shakti Peenya Lab", "Janu Tech Hub", "Geetha Electronics"];
                        const users = ["apex_procure_01", "shakti_research_lead", "janu_ops_mgr", "geetha_dev_03"];
                        const ips = ["106.51.102.44", "117.198.8.129", "106.51.88.93", "117.198.45.210"];
                        
                        const randomIdx = Math.floor(Math.random() * clientNodes.length);
                        const timestamp = new Date().toLocaleTimeString();
                        
                        // Push log
                        const newLog = {
                            id: Date.now(),
                            type: "success",
                            text: `[${new Date().toISOString().slice(0, 10)} ${timestamp}] - User '${users[randomIdx]}' authenticated from IP ${ips[randomIdx]} -> Simulated healthping ping node success.`
                        };
                        setAuditLogs(prev => [newLog, ...prev.slice(0, 15)]);
                        notification.info({
                            message: "Dynamic Session Synced",
                            description: `Telemetry ping received from client user '${users[randomIdx]}' node Suspend.`,
                            placement: "bottomLeft",
                            duration: 4
                        });
                    }
                }, 50000); // every 50 seconds
                return () => clearInterval(simulationTimer);
            }, [activeRole]);

            const fetchDatabaseLedger = async () => {
                if (!activeUser) return;
                try {
                    const headers = {};
                    if (activeRole === 'admin') {
                        headers["X-Admin-Secret-Key"] = localStorage.getItem("admin_secret_key") || "";
                    }
                    const res = await fetch(`${API_URL}/orders/history?customer_name=${encodeURIComponent(activeUser)}`, {
                        headers: headers
                    });
                    if (res.ok) {
                        const data = await res.json();
                        setDatabaseLedgerLogs(data);
                    }
                } catch (e) {
                    console.error("SQL Relational logs loading failed:", e);
                }
            };

            useEffect(() => {
                if (currentTab === 'history' || currentTab === 'ledger') {
                    fetchDatabaseLedger();
                }
            }, [currentTab, ledgerFilter]);

            // Cart Actions
            const addToCart = (product) => {
                const qty = basket[product.product_id] || 0;
                if (qty >= product.stock_count) {
                    message.warning(`Insufficient warehouse quantity available for item: ${product.name}`);
                    return;
                }
                setBasket(prev => ({
                    ...prev,
                    [product.product_id]: qty + 1
                }));
                message.success(`${product.name} added to cart`);
            };

            const removeFromCart = (pid) => {
                if (basket[pid] > 1) {
                    setBasket(prev => ({ ...prev, [pid]: prev[pid] - 1 }));
                } else {
                    const updated = { ...basket };
                    delete updated[pid];
                    setBasket(updated);
                }
            };

            const totalBasketItems = Object.values(basket).reduce((a, b) => a + b, 0);

            // Checkout Commit
            const handleCheckout = async () => {
                if (!shipName || !shipAddress) {
                    message.error("Please complete all required shipping parameters.");
                    return;
                }
                const itemsArray = Object.keys(basket).map(pid => ({
                    product_id: parseInt(pid),
                    quantity: basket[pid]
                }));

                if (itemsArray.length === 0) {
                    message.warning("Your cart is empty.");
                    return;
                }

                if (paymentMethod === "ESCROW_TOKEN_GRANT") {
                    if (!shipToken) {
                        message.error("Please enter encrypted Emergency Failover Token payload.");
                        return;
                    }
                    try {
                        const response = await fetch(`${API_URL}/orders/checkout-token`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                customer_name: shipName,
                                shipping_address: shipAddress,
                                token_payload: shipToken,
                                items: itemsArray
                            })
                        });
                        const data = await response.json();
                        if (response.ok) {
                            setBasket({});
                            if (data.sms_dispatched) {
                                message.success("🚀 Automated 2-Hour Delivery Dispatch Text Message Transmitted to Client Cellular Node Successfully!");
                            }
                            setSuccessMsg(`Order authorized under recovery protocols. Emergency dispatcher initialized. Invoiced ₹${parseFloat(data.total_amount).toFixed(2)} safely to prepaid B2B escrow contracts.`);
                            setCurrentTab('success');
                        } else {
                            message.error(data.detail || "Failover token rejected.");
                        }
                    } catch (e) {
                        message.error("Network dropped during secure recovery token checkout.");
                    }
                } else {
                    if (paymentMethod === "Credit Card" && !shipCard) {
                        message.error("Please specify corporate line purchase card token string.");
                        return;
                    }
                    try {
                        const response = await fetch(`${API_URL}/orders`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                customer_name: shipName,
                                shipping_address: shipAddress,
                                payment_method: paymentMethod,
                                items: itemsArray
                            })
                        });
                        const data = await response.json();
                        if (response.ok) {
                            setBasket({});
                            setSuccessMsg(`Order registered cleanly in customer accounts. Invoiced total: ₹${parseFloat(data.total_amount).toFixed(2)}.`);
                            setCurrentTab('success');
                        } else {
                            message.error(data.detail || "Transaction aborted.");
                        }
                    } catch (e) {
                        message.error("Database routing connection failed.");
                    }
                }
            };

            // Stress Telemetry Handler
            const runStressTelemetry = async () => {
                if (!selectedStressProduct) return;
                setStressLoading(true);
                try {
                    const response = await fetch(`${API_URL}/simulation/stress-test`, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            product_id: selectedStressProduct.product_id,
                            temperature: parseFloat(stressTemp),
                            runtime_hours: parseFloat(stressHours)
                        })
                    });
                    if (response.ok) {
                        const data = await response.json();
                        setStressResult(data);
                    } else {
                        message.error("Failure executing degradation math telemetry.");
                    }
                } catch (e) {
                    message.error("Simulation endpoint unreachable.");
                } finally {
                    setStressLoading(false);
                }
            };

            // Wishlist Handlers
            const fetchWishlist = async () => {
                try {
                    const res = await fetch(`${API_URL}/wishlist`);
                    if (res.ok) {
                        const data = await res.json();
                        setWishlist(data);
                    }
                } catch (e) {
                    console.error("Wishlist loading failed:", e);
                }
            };

            useEffect(() => {
                if (activeUser && activeRole !== 'admin') {
                    fetchWishlist();
                }
            }, [activeUser]);

            const addToWishlist = async (productId) => {
                try {
                    await fetch(`${API_URL}/wishlist`, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ product_id: productId })
                    });
                    message.success("Item saved to wishlist!");
                    fetchWishlist();
                } catch (e) {
                    console.error(e);
                }
            };

            const removeFromWishlist = async (productId) => {
                try {
                    const res = await fetch(`${API_URL}/wishlist/${productId}`, { method: 'DELETE' });
                    if (res.ok) {
                        message.success("Item dropped from wishlist.");
                        fetchWishlist();
                    }
                } catch (e) {
                    console.error(e);
                }
            };

            const moveWishlistToCart = (product) => {
                addToCart(product);
                removeFromWishlist(product.product_id);
            };

            // One-Click Route Optimization Trigger
            const triggerRouteOptimization = () => {
                setRadarActive(true);
                message.loading({ content: "Recalculating optimal drone/carrier pipeline...", key: "optimize-msg" });
                
                // Animate steps progression
                setDispatchProgress(0);
                setTimeout(() => setDispatchProgress(1), 1000);
                setTimeout(() => setDispatchProgress(2), 2000);
                setTimeout(() => {
                    setDispatchProgress(3);
                    setRadarActive(false);
                    message.success({ content: "Fulfillment carrier route fully optimized! Drones online.", key: "optimize-msg", duration: 3 });
                }, 3000);
            };

            // Sourcing dispatch pipeline acknowledgments
            const executeLogisticsMoveState = async (orderId) => {
                try {
                    const res = await fetch(`${API_URL}/orders/${orderId}/deliver`, { method: 'PATCH' });
                    if (res.ok) {
                        message.success(`🚚 Shipment #GC-${orderId} logistics state advanced successfully!`);
                        fetchDatabaseLedger();
                    }
                } catch (e) {
                    message.error("Logistics state movement failed.");
                }
            };

            const executeOrderCancelAdmin = async (orderId) => {
                if (!confirm(`Are you absolutely sure you want to cancel Order #GC-${orderId} and restore inventory?`)) return;
                try {
                    const res = await fetch(`${API_URL}/orders/${orderId}/cancel`, { method: 'DELETE' });
                    if (res.ok) {
                        message.info(`🛑 Order #GC-${orderId} cancelled. Inventory restored.`);
                        fetchDatabaseLedger();
                    }
                } catch (e) {
                    message.error("Order cancellation failed.");
                }
            };

            // Telemetry dispatches counter
            const getSelectedHubsCount = () => {
                const data = contractOrders[selectedOrderId];
                if (!data) return 0;
                return data.hubs.filter(h => h.selected).length;
            };

            // Sign Out
            const handleLogout = () => {
                if (!confirm("Are you sure you want to exit B2B session control?")) return;
                localStorage.removeItem("active_operator_session_token");
                localStorage.removeItem("active_operator_role");
                localStorage.removeItem("permission_tier");
                localStorage.removeItem("admin_secret_key");
                setActiveUser(null);
                setActiveRole(null);
                setCurrentTab('catalog');
                setBasket({});
                setWishlist([]);
                message.info("Signed out of B2B session.");
            };

            // Helper to get selected order object
            const selectedOrderObj = contractOrders[selectedOrderId] || {};

            return (
                <ConfigProvider
                    theme={{
                        token: {
                            colorPrimary: '#1e40af', // corporate deep blue
                            colorSuccess: '#10b981', // vibrant emerald green
                            colorWarning: '#f59e0b', // amber countdown alerts
                            borderRadius: 8,
                            fontFamily: "'Space Grotesk', sans-serif"
                        }
                    }}
                >
                    <Layout style={{ minHeight: '100vh', background: '#f8fafc' }}>
                        
                        {/* NAVBAR / HEADER */}
                        <Header style={{ 
                            background: 'linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%)', 
                            padding: '0 24px', 
                            display: 'flex', 
                            alignItems: 'center', 
                            justifyContent: 'space-between',
                            boxShadow: '0 4px 15px rgba(30, 64, 175, 0.15)',
                            position: 'sticky',
                            top: 0,
                            zIndex: 100,
                            height: '64px'
                        }}>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '15px', cursor: 'pointer' }} onClick={() => setCurrentTab(activeRole === 'admin' ? 'history' : 'catalog')}>
                                <svg style={{ width: '32px', height: '32px' }} viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                                    <polygon points="50,5 90,28 90,72 50,95 10,72 10,28" fill="#2563eb" stroke="#ffffff" strokeWidth="6"/>
                                    <text x="50" y="62" fontFamily="'Outfit', sans-serif" fontWeight="900" fontSize="38" fill="#ffffff" textAnchor="middle">G</text>
                                </svg>
                                <span style={{ color: '#ffffff', fontSize: '20px', fontWeight: 800, fontFamily: "'Outfit', sans-serif", letterSpacing: '0.5px' }}>
                                    gadget<span style={{ color: '#60a5fa' }}>.cart</span>
                                </span>
                            </div>

                            {activeUser && (
                                <div style={{ display: 'flex', alignItems: 'center', gap: '20px' }}>
                                    
                                    {/* NAVIGATION TABS FOR STANDARD CLIENTS */}
                                    {activeRole !== 'admin' && (
                                        <>
                                            <Button type="text" style={{ color: currentTab === 'catalog' ? '#60a5fa' : '#ffffff', fontWeight: 600 }} onClick={() => { setCurrentTab('catalog'); loadProducts(); }}>
                                                Operational Grid
                                            </Button>
                                            <Button type="text" style={{ color: currentTab === 'history' ? '#60a5fa' : '#ffffff', fontWeight: 600 }} onClick={() => { setCurrentTab('history'); setLedgerFilter('contract'); }}>
                                                Contract Ledger
                                            </Button>
                                            <Badge count={totalBasketItems} offset={[10, 0]} color="#10b981">
                                                <Button type="primary" icon={<ShoppingCartOutlined />} onClick={() => setCartOpen(true)} style={{ background: 'rgba(255,255,255,0.15)', borderColor: 'transparent', fontWeight: 'bold' }}>
                                                    Basket
                                                </Button>
                                            </Badge>
                                        </>
                                    )}

                                    {/* NAVIGATION TABS FOR ADMIN */}
                                    {activeRole === 'admin' && (
                                        <>
                                            <Button 
                                                type="text" 
                                                style={{ color: currentTab === 'history' ? '#60a5fa' : '#ffffff', fontWeight: 700, fontSize: '13.5px', textTransform: 'uppercase', letterSpacing: '0.5px' }} 
                                                onClick={() => setCurrentTab('history')}
                                            >
                                                Command Dashboard
                                            </Button>
                                            
                                            <Button 
                                                type="text" 
                                                style={{ color: currentTab === 'ledger' ? '#60a5fa' : '#ffffff', fontWeight: 700, fontSize: '13.5px', textTransform: 'uppercase', letterSpacing: '0.5px' }} 
                                                onClick={() => { setCurrentTab('ledger'); setLedgerFilter('all'); }}
                                            >
                                                📜 Log History Ledger
                                            </Button>
                                        </>
                                    )}
                                    <Button 
                                        type="default"
                                        style={{ background: '#ffffff', color: '#1e40af', fontWeight: 700, borderRadius: '8px' }}
                                        onClick={() => setCurrentTab(activeRole === 'admin' ? 'history' : 'catalog')}
                                    >
                                        Return to Provisioning Grid
                                    </Button>

                                    {/* USER PROFILE CARD */}
                                    <div 
                                        style={{ position: 'relative', display: 'flex', alignItems: 'center', gap: '8px', background: 'rgba(255,255,255,0.1)', padding: '5px 12px', borderRadius: '20px', cursor: 'pointer', border: '1px solid rgba(255,255,255,0.15)' }}
                                        onClick={() => setProfileMenuOpen(!profileMenuOpen)}
                                    >
                                        <div style={{ width: '24px', height: '24px', borderRadius: '50%', background: '#60a5fa', color: '#1e3a8a', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 'bold', fontSize: '12px' }}>
                                            {activeUser.charAt(0).toUpperCase()}
                                        </div>
                                        <span style={{ color: '#ffffff', fontSize: '13.5px', fontWeight: 600 }}>{activeUser}</span>
                                        <span style={{ color: '#93c5fd', fontSize: '9px' }}>▼</span>

                                        {profileMenuOpen && (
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
                                        )}
                                    </div>

                                </div>
                            )}
                        </Header>

                        {/* WORKSPACE */}
                        <Content style={{ padding: '24px', width: '100%', maxWidth: '1440px', margin: '0 auto' }}>
                            
                            {/* IF LOGGED OUT - RENDER LOGIN GATE */}
                            {!activeUser && (
                                <LoginHUD onLoginSuccess={(user, role) => {
                                    setActiveUser(user);
                                    setActiveRole(role);
                                    setShipName(user);
                                    syncAddressForSeededUser(user);
                                    if (role === 'admin') {
                                        setCurrentTab('history');
                                    } else {
                                        setCurrentTab('catalog');
                                        loadProducts();
                                    }
                                }} />
                            )}

                            {/* IF LOGGED IN CLIENT - RENDER CLIENT PORTAL VIEW */}
                            {activeUser && activeRole !== 'admin' && (
                                <div>
                                    {currentTab === 'catalog' && (
                                        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
                                            
                                            {/* SEARCH AND FILTER SHEET */}
                                            <Card className="premium-card" style={{ padding: '5px' }}>
                                                <div className="search-bar-container">
                                                    <div style={{ display: 'flex', gap: '15px', alignItems: 'center', flexWrap: 'wrap' }}>
                                                        <span style={{ fontWeight: 800, fontSize: '16px', color: '#1e40af', borderRight: '2.5px solid #e2e8f0', paddingRight: '15px', fontFamily: "'Outfit', sans-serif" }}>
                                                            B2B Catalog Filter
                                                        </span>
                                                    <Input 
                                                        placeholder="Search components (e.g. Arduino, ESP32, Sensor)..." 
                                                        prefix={<SearchOutlined style={{ color: '#94a3b8' }} />} 
                                                        value={searchQuery}
                                                        onChange={e => { setSearchQuery(e.target.value); loadProducts(e.target.value, searchCategory); }}
                                                        style={{ width: '320px', borderRadius: '6px', padding: '12px 16px' }}
                                                    />
                                                    <Select
                                                        value={searchCategory}
                                                        onChange={val => { setSearchCategory(val); loadProducts(searchQuery, val); }}
                                                        style={{ width: '180px' }}
                                                        options={[
                                                            { value: 'all', label: 'All Specialties' },
                                                            { value: 'Microcontroller', label: 'Microcontrollers' },
                                                            { value: 'Sensor', label: 'Sensors' },
                                                            { value: 'Wireless Module', label: 'Wireless Modules' },
                                                            { value: 'Actuator', label: 'Actuators' }
                                                        ]}
                                                    />
                                                    <Button type="primary" onClick={() => loadProducts(searchQuery, searchCategory)} style={{ borderRadius: '6px' }}>
                                                        Query Catalog
                                                    </Button>
                                                </div>
                                            </div>
                                            </Card>

                                            {/* CATALOG PRODUCTS GRID */}
                                            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '20px' }}>
                                                {catalogProducts.map(product => {
                                                    const isLowStock = product.stock_count < 5;
                                                    return (
                                                        <div key={product.product_id} style={{ display: 'flex', flexDirection: 'column' }}>
                                                            <Card 
                                                                className="premium-card catalog-card" 
                                                                style={{ padding: '0px', height: '100%', overflow: 'hidden' }}
                                                                bodyStyle={{ display: 'flex', flexDirection: 'column', height: '100%', padding: '16px', justify: 'space-between' }}
                                                            >
                                                                <div style={{ flex: 1 }}>
                                                                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
                                                                        <Tag color="#1e40af" style={{ fontWeight: 'bold', textTransform: 'uppercase', fontSize: '9.5px', borderRadius: '4px' }}>
                                                                            {product.category}
                                                                        </Tag>
                                                                        <Button type="text" shape="circle" icon={<HeartOutlined style={{ color: '#ef4444' }} />} onClick={() => addToWishlist(product.product_id)} />
                                                                    </div>
                                                                    <h3 style={{ fontSize: '15.5px', fontWeight: 800, color: '#0f172a', marginBottom: '6px', fontFamily: "'Outfit', sans-serif" }}>
                                                                        {product.name}
                                                                    </h3>
                                                                    
                                                                    <div style={{ fontSize: '12px', color: '#64748b', lineStyle: 'italic', marginBottom: '10px', height: '36px', overflow: 'hidden', textOverflow: 'ellipsis', display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical' }}>
                                                                        {product.description}
                                                                    </div>
                                                                    
                                                                    <div style={{ background: '#f8fafc', border: '1px solid #cbd5e1', borderRadius: '6px', padding: '10px', fontSize: '11.5px', marginBottom: '12px' }}>
                                                                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}><span>DC Rating:</span><strong>{product.operating_voltage}V</strong></div>
                                                                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}><span>Protocol:</span><strong>{product.protocol}</strong></div>
                                                                        <div style={{ display: 'flex', justifyContent: 'space-between' }}><span>Max Safety:</span><strong style={{ color: '#ef4444' }}>{product.max_temp_celsius}°C</strong></div>
                                                                    </div>
                                                                </div>

                                                                <div>
                                                                    {isLowStock && (
                                                                        <div style={{ background: 'rgba(220, 38, 38, 0.05)', border: '1px solid #f87171', color: '#dc2626', fontSize: '10px', fontWeight: 'bold', padding: '6px', borderRadius: '4px', marginBottom: '10px', display: 'flex', gap: '4px' }}>
                                                                            <span>🚨</span> INVENTORY SHORTAGE ALERT
                                                                        </div>
                                                                    )}

                                                                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
                                                                        <div style={{ fontSize: '20px', fontWeight: 800, color: '#10b981', fontFamily: "'Space Grotesk', sans-serif" }}>
                                                                            ₹{parseFloat(product.price).toFixed(2)}
                                                                        </div>
                                                                        <div style={{ fontSize: '11px', color: '#64748b', fontWeight: 'bold' }}>
                                                                            Stock: {product.stock_count} units
                                                                        </div>
                                                                    </div>

                                                                    <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                                                                        <Button type="primary" block style={{ background: '#1e40af', borderColor: '#1e40af' }} onClick={() => addToCart(product)}>
                                                                            Add to Cart
                                                                        </Button>
                                                                        <Button block style={{ color: '#0369a1', background: '#e0f2fe', borderColor: '#bae6fd' }} onClick={() => { setSelectedStressProduct(product); setStressModalOpen(true); setStressResult(null); }}>
                                                                            🛠️ Initialize Stress Test
                                                                        </Button>
                                                                    </div>
                                                                </div>
                                                            </Card>
                                                        </div>
                                                    );
                                                })}
                                            </div>
                                        </div>
                                    )}

                                    {/* CLIENT CHECKOUT PAGE */}
                                    {currentTab === 'checkout' && (
                                        <Card className="premium-card" style={{ maxWidth: '700px', margin: '0 auto', padding: '10px' }}>
                                            <Button type="default" style={{ marginBottom: '20px' }} onClick={() => setCurrentTab('catalog')}>
                                                « Return to Operational Grid
                                            </Button>
                                            <h2 style={{ fontSize: '20px', fontWeight: 800, color: '#0f172a', marginBottom: '6px', fontFamily: "'Outfit', sans-serif" }}>
                                                Review & Authorize B2B Hardware Transfer
                                            </h2>
                                            <p style={{ color: '#64748b', fontSize: '12px', borderBottom: '2px solid #e2e8f0', paddingBottom: '12px', marginBottom: '20px' }}>
                                                Prepaid B2B Escrow Channel • Zero-Cash Gateway Failsafes Available
                                            </p>

                                            <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                                <div>
                                                    <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '6px' }}>Consignee Account Name*</label>
                                                    <Input value={shipName} onChange={e => setShipName(e.target.value)} placeholder="e.g. Krithika D.V" />
                                                </div>
                                                <div>
                                                    <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '6px' }}>Shipping Logistics Destination Address*</label>
                                                    <Input value={shipAddress} onChange={e => setShipAddress(e.target.value)} placeholder="e.g. Shakti Foundation HQ, Block C, Chennai" />
                                                </div>
                                                
                                                <div>
                                                    <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '8px' }}>Select B2B Billing Authorization Gateway*</label>
                                                    <Radio.Group value={paymentMethod} onChange={e => setPaymentMethod(e.target.value)} style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                                                        <Radio value="Credit Card">
                                                            <strong>Corporate Line Purchase Card Token</strong>
                                                        </Radio>
                                                        <Radio value="Cash on Delivery">
                                                            <strong>Cash on Delivery (Standard Verification)</strong>
                                                        </Radio>
                                                        <Radio value="ESCROW_TOKEN_GRANT">
                                                            <strong style={{ color: '#2563eb' }}>Apply Emergency Failover Token (Zero-Cash Escrow Settlement)</strong>
                                                        </Radio>
                                                    </Radio.Group>
                                                </div>

                                                {paymentMethod !== "ESCROW_TOKEN_GRANT" && paymentMethod !== "Cash on Delivery" && (
                                                    <div>
                                                        <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#475569', display: 'block', marginBottom: '6px' }}>Commercial Account Purchase Card Number Token*</label>
                                                        <Input value={shipCard} onChange={e => setShipCard(e.target.value)} placeholder="•••• •••• •••• 2311" />
                                                    </div>
                                                )}

                                                {paymentMethod === "ESCROW_TOKEN_GRANT" && (
                                                    <div style={{ background: '#eff6ff', border: '1.5px dashed #2563eb', padding: '15px', borderRadius: '8px' }}>
                                                        <label style={{ fontWeight: 'bold', fontSize: '12px', color: '#1e40af', display: 'block', marginBottom: '6px' }}>Encrypted Failover Recovery Token Payload Key*</label>
                                                        <Input value={shipToken} onChange={e => setShipToken(e.target.value)} placeholder="e.g. TOKEN-FAILOVER-SHAKTI-2026" />
                                                        <span style={{ fontSize: '11px', color: '#475569', display: 'block', marginTop: '6px' }}>
                                                            ⚠️ Authorized multi-cloud recovery contracts bypass card lines and debit B2B escrow accounts instantly.
                                                        </span>
                                                    </div>
                                                )}

                                                <div style={{ background: 'rgba(16, 185, 129, 0.05)', border: '1.5px dashed #10b981', borderRadius: '6px', padding: '12px', fontSize: '12.5px', color: '#047857' }}>
                                                    ⚡ <strong>B2B Failsafe Rule Active:</strong> Sourcing a quantity of 2 or more of microcontrollers or sensors automatically injects a 3rd identical safety unit into your shipment completely free of charge.
                                                </div>

                                                <Button type="primary" size="large" onClick={handleCheckout} style={{ background: '#10b981', borderColor: '#10b981', fontWeight: 'bold', fontSize: '15px', height: '48px', marginTop: '10px' }}>
                                                    Authorize Electronic Hardware Transfer
                                                </Button>
                                            </div>
                                        </Card>
                                    )}

                                    {/* SUCCESS TAB */}
                                    {currentTab === 'success' && (
                                        <Card className="premium-card" style={{ maxWidth: '600px', margin: '0 auto', textAlign: 'center', padding: '30px' }}>
                                            <div style={{ width: '60px', height: '60px', borderRadius: '50%', background: '#d1fae5', color: '#10b981', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '30px', margin: '0 auto 20px' }}>
                                                ✓
                                            </div>
                                            <h2 style={{ fontSize: '22px', fontWeight: 800, color: '#0f172a', marginBottom: '10px', fontFamily: "'Outfit', sans-serif" }}>
                                                Transaction Authorized. Critical Hardware Dispatched.
                                            </h2>
                                            <p style={{ color: '#475569', fontSize: '13.5px', marginBottom: '24px' }}>
                                                {successMsg}
                                            </p>
                                            <Button type="primary" onClick={() => setCurrentTab('history')} style={{ background: '#1e40af', borderColor: '#1e40af' }}>
                                                Audit Relational Postgres Ledger Records
                                            </Button>
                                        </Card>
                                    )}

                                    {/* SQL LEDGER HISTORY FOR CLIENTS */}
                                    {currentTab === 'history' && (
                                        <Card className="premium-card">
                                            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '2px solid #e2e8f0', paddingBottom: '15px', marginBottom: '20px' }}>
                                                <div>
                                                    <h2 style={{ fontSize: '20px', fontWeight: 800, color: '#0f172a', fontFamily: "'Outfit', sans-serif" }}>
                                                        Relational Log History Ledger
                                                    </h2>
                                                    <span style={{ fontSize: '11px', color: '#64748b' }}>Strict Row-Level Privacy Isolation Enforced</span>
                                                </div>
                                                <Radio.Group value={ledgerFilter} onChange={e => setLedgerFilter(e.target.value)} size="small">
                                                    <Radio.Button value="all">All Logs</Radio.Button>
                                                    <Radio.Button value="contract">Contracts</Radio.Button>
                                                    <Radio.Button value="routine">Routine</Radio.Button>
                                                </Radio.Group>
                                            </div>

                                            <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
                                                {databaseLedgerLogs.length === 0 ? (
                                                    <div style={{ textAlign: 'center', padding: '40px', color: '#64748b' }}>
                                                        No transactional log records currently exist in the database ledger for client "{activeUser}".
                                                    </div>
                                                ) : (
                                                    databaseLedgerLogs.map(log => (
                                                        <Card key={log.order_id} style={{ border: '1.5px solid #e2e8f0', borderRadius: '8px', padding: '5px' }}>
                                                            <div style={{ display: 'flex', justifyContent: 'space-between', background: '#f8fafc', padding: '10px', borderRadius: '6px', fontSize: '12px', fontWeight: 'bold', color: '#475569', marginBottom: '12px' }}>
                                                                <div>DATE: {new Date(log.ordered_at).toLocaleDateString()}</div>
                                                                <div>CODE: #GC-{log.order_id}</div>
                                                                <div style={{ color: '#10b981' }}>TOTAL: ₹{parseFloat(log.total_amount).toFixed(2)}</div>
                                                            </div>
                                                            <div style={{ padding: '0 10px' }}>
                                                                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px', fontSize: '13px' }}>
                                                                    <span>SLA Tier: <strong>{log.active_sla_tier || 'Standard SLA'}</strong></span>
                                                                    <span>Gateway: <strong>{log.payment_method}</strong></span>
                                                                </div>
                                                                <div style={{ background: '#f1f5f9', borderRadius: '6px', padding: '10px 15px', marginBottom: '10px' }}>
                                                                    <div style={{ fontSize: '10.5px', color: '#64748b', fontWeight: 'bold', textTransform: 'uppercase', marginBottom: '4px' }}>Sourced Item:</div>
                                                                    <div style={{ fontSize: '13px', fontWeight: 'bold' }}>
                                                                        📦 {log.product_name} (x{log.quantity}) {log.is_redundancy_gift && <Tag color="green" style={{ marginLeft: '8px', fontSize: '10px' }}>Redundancy spare Failsafe</Tag>}
                                                                    </div>
                                                                </div>
                                                                <div style={{ fontSize: '12.5px', color: '#475569' }}>
                                                                    Destination: <strong>{log.shipping_address}</strong>
                                                                </div>
                                                                <div style={{ marginTop: '10px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                                                                    <Tag color={log.order_status === 'Delivered' ? 'green' : 'blue'}>{log.order_status}</Tag>
                                                                    {log.order_status === 'Delivered' && (
                                                                        <div style={{ fontSize: '12px', color: '#10b981', fontWeight: 'bold' }}>✓ SLA Verified</div>
                                                                    )}
                                                                </div>
                                                            </div>
                                                        </Card>
                                                    ))
                                                )}
                                            </div>
                                        </Card>
                                    )}
                                </div>
                            )}

                            {/* IF LOGGED IN ADMIN - RENDER INDUSTRIAL PROVISIONING React DASHBOARD */}
                            {activeUser && activeRole === 'admin' && (
                                <div>
                                    
                                    {/* DASHBOARD TAB */}
                                    {currentTab === 'history' && (
                                        <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
                                            
                                            {/* DASHBOARD MAIN GRID */}
                                            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(12, 1fr)', gap: '24px' }}>
                                                
                                                {/* Left Column (Span 4): Active Contract Orders Table */}
                                                <div style={{ gridColumn: 'span 4' }}>
                                                    <Card 
                                                        className="premium-card" 
                                                        title={<span style={{ fontWeight: 800, fontSize: '15px', color: '#1e3a8a', textTransform: 'uppercase', letterSpacing: '0.5px' }}>Active Contract Orders</span>}
                                                        bodyStyle={{ padding: 0 }}
                                                    >
                                                        <div style={{ overflowX: 'auto' }}>
                                                            <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
                                                                <thead>
                                                                    <tr style={{ background: '#f8fafc', borderBottom: '1.5px solid #cbd5e1' }}>
                                                                        <th style={{ padding: '12px 16px', fontSize: '11px', fontWeight: 800, color: '#475569', textTransform: 'uppercase' }}>Order ID</th>
                                                                        <th style={{ padding: '12px 16px', fontSize: '11px', fontWeight: 800, color: '#475569', textTransform: 'uppercase' }}>Client Node</th>
                                                                        <th style={{ padding: '12px 16px', fontSize: '11px', fontWeight: 800, color: '#475569', textTransform: 'uppercase' }}>Asset</th>
                                                                        <th style={{ padding: '12px 16px', fontSize: '11px', fontWeight: 800, color: '#475569', textTransform: 'uppercase' }}>SLA Timer</th>
                                                                    </tr>
                                                                </thead>
                                                                <tbody>
                                                                    {Object.keys(contractOrders).map(id => {
                                                                        const order = contractOrders[id];
                                                                        const isSelected = parseInt(id) === selectedOrderId;
                                                                        const secondsLeft = countdowns[id] || 0;
                                                                        const hours = Math.floor(secondsLeft / 3600);
                                                                        const minutes = Math.floor((secondsLeft % 3600) / 60);
                                                                        const seconds = secondsLeft % 60;
                                                                        const timeStr = secondsLeft > 0 ? `⏳ ${String(hours).padStart(2, '0')}:${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}` : '⏳ SLA Breached';

                                                                        return (
                                                                            <tr 
                                                                                key={id}
                                                                                style={{ 
                                                                                    cursor: 'pointer', 
                                                                                    borderBottom: '1px solid #e2e8f0', 
                                                                                    background: isSelected ? 'rgba(37, 99, 235, 0.08)' : 'transparent',
                                                                                    borderLeft: isSelected ? '4px solid #2563eb' : 'none',
                                                                                    transition: 'background-color 0.2s'
                                                                                }}
                                                                                onClick={() => { setSelectedOrderId(parseInt(id)); setDispatchProgress(2); }}
                                                                            >
                                                                                <td style={{ padding: '14px 16px', fontSize: '12.5px', fontWeight: 'bold' }}>#GC-{id}</td>
                                                                                <td style={{ padding: '14px 16px', fontSize: '12.5px', fontWeight: 'bold' }}>{order.client}</td>
                                                                                <td style={{ padding: '14px 16px', fontSize: '11.5px', color: '#475569' }}>{order.asset}</td>
                                                                                <td style={{ padding: '14px 16px', fontSize: '12px', fontWeight: 'bold', color: secondsLeft > 0 ? '#f59e0b' : '#dc2626' }}>{timeStr}</td>
                                                                            </tr>
                                                                        );
                                                                    })}
                                                                </tbody>
                                                            </table>
                                                        </div>
                                                    </Card>
                                                </div>

                                                {/* Center Column (Span 5): Fulfillment Sources, Drones & Map */}
                                                <div style={{ gridColumn: 'span 5', display: 'flex', flexDirection: 'column', gap: '20px' }}>
                                                    
                                                    {/* SHORTAGE ALERT BANNER */}
                                                    <div style={{ background: 'rgba(245, 158, 11, 0.05)', border: '1.5px solid #f59e0b', borderRadius: '8px', padding: '12px 15px', color: '#d97706', fontSize: '12.5px', fontWeight: 'bold', display: 'flex', alignItems: 'center', gap: '8px' }}>
                                                        <span>⚠️</span> {selectedOrderObj.shortageText}
                                                    </div>

                                                    {/* OPTIMAL SOURCING PANEL */}
                                                    <Card 
                                                        className="premium-card"
                                                        title={<span style={{ fontWeight: 800, fontSize: '15px', color: '#1e3a8a', textTransform: 'uppercase', letterSpacing: '0.5px' }}>Optimal Sourcing Vendors</span>}
                                                    >
                                                        <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', marginBottom: '15px' }}>
                                                            {selectedOrderObj.hubs && selectedOrderObj.hubs.map(hub => {
                                                                const isHighlighted = hub.id === selectedHubId;
                                                                return (
                                                                    <div 
                                                                        key={hub.id}
                                                                        className="premium-card"
                                                                        style={{ 
                                                                            display: 'flex', 
                                                                            alignItems: 'center', 
                                                                            justifyContent: 'space-between', 
                                                                            padding: '10px 14px', 
                                                                            background: hub.selected ? '#f0f7ff' : '#ffffff',
                                                                            border: isHighlighted ? '2px solid #2563eb' : '1px solid #cbd5e1',
                                                                            cursor: 'pointer'
                                                                        }}
                                                                        onClick={() => setSelectedHubId(hub.id)}
                                                                    >
                                                                        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                                                                            <Switch 
                                                                                size="small" 
                                                                                checked={hub.selected} 
                                                                                onChange={(val, e) => { e.stopPropagation(); toggleHubInState(hub.id); }}
                                                                                style={{ accentColor: '#2563eb' }}
                                                                            />
                                                                            <div>
                                                                                <h4 style={{ fontSize: '13px', fontWeight: 'bold', color: '#0f172a' }}>{hub.name}</h4>
                                                                                <span style={{ fontSize: '11px', color: '#64748b' }}>📍 Transit Leg 2: {hub.distance}</span>
                                                                            </div>
                                                                        </div>
                                                                        <div style={{ textAlign: 'right', display: 'flex', flexDirection: 'column', gap: '3px' }}>
                                                                            <Badge status={hub.badgeClass} text={<span style={{ fontSize: '11px', fontWeight: 'bold' }}>{hub.status}</span>} />
                                                                            <span style={{ fontSize: '10px', color: '#64748b' }}>{hub.stock}</span>
                                                                        </div>
                                                                    </div>
                                                                );
                                                            })}
                                                        </div>

                                                        {/* Dynamic Sourcing Item details */}
                                                        {selectedOrderObj.hubs && selectedOrderObj.hubs.find(h => h.id === selectedHubId) && (() => {
                                                            const hub = selectedOrderObj.hubs.find(h => h.id === selectedHubId);
                                                            return (
                                                                <div style={{ border: '1.5px solid #cbd5e1', borderRadius: '8px', padding: '12px', background: '#f8fafc', display: 'flex', gap: '12px', alignItems: 'center', marginBottom: '15px' }}>
                                                                    <div className="vendor-preview-frame">
                                                                        <img className="vendor-preview-img" src={hub.photo || 'storefront_preview.png'} />
                                                                    </div>
                                                                    <div style={{ flex: 1, fontSize: '11.5px', color: '#475569' }}>
                                                                        <h4 style={{ fontSize: '13px', fontWeight: 'bold', color: '#0f172a', marginBottom: '4px' }}>{hub.name}</h4>
                                                                        <div>🏢 <strong>Leg 1 (HQ ➡️ Shop):</strong> <span style={{ color: '#2563eb', fontWeight: 600 }}>{hub.leg1_dist} (~{hub.leg1_time})</span></div>
                                                                        <div style={{ marginTop: '2px' }}>🚚 <strong>Leg 2 (Shop ➡️ Client):</strong> <span style={{ color: '#10b981', fontWeight: 600 }}>{hub.leg2_dist} (~{hub.leg2_time})</span></div>
                                                                        <div style={{ borderTop: '1px dashed #cbd5e1', marginTop: '6px', paddingTop: '4px', fontWeight: 'bold', color: '#0f172a' }}>
                                                                            🛰️ Combined Cycle ETA: <span style={{ color: '#f59e0b', fontWeight: 800 }}>~{hub.total_time}</span>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                            );
                                                        })()}

                                                        {/* Vector SVG routing map */}
                                                        <div style={{ border: '1.5px solid #cbd5e1', borderRadius: '8px', background: '#fafafa', overflow: 'hidden', height: '150px' }}>
                                                            <VectorMap order={selectedOrderObj} selectedHubId={selectedHubId} />
                                                        </div>
                                                    </Card>

                                                    {/* AUTONOMOUS DISPATCH MATRIX WIDGET */}
                                                    <Card 
                                                        className="premium-card" 
                                                        title={
                                                            <div style={{ display: 'flex', justify: 'space-between', alignItems: 'center', width: '100%' }}>
                                                                <span style={{ fontWeight: 800, fontSize: '14px', color: '#1e3a8a', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
                                                                    Autonomous Dispatch Matrix
                                                                </span>
                                                                <Tag color="purple" style={{ margin: 0, fontSize: '10px', textTransform: 'uppercase', fontWeight: 'bold' }}>Drone/Courier Node</Tag>
                                                            </div>
                                                        }
                                                    >
                                                        <div style={{ marginBottom: '18px' }}>
                                                            <WarmupSteps Matrix />
                                                            <Steps 
                                                                size="small" 
                                                                current={dispatchProgress} 
                                                                items={[
                                                                    { title: 'Ledger Authed', description: 'Session verified' },
                                                                    { title: 'Escrow Locked', description: 'Capital secured' },
                                                                    { title: 'Vendor Ping', description: 'Sourcing synced' },
                                                                    { title: 'Drone Active', description: 'Courier dispatched' }
                                                                ]} 
                                                            />
                                                        </div>
                                                        
                                                        <Button 
                                                            type="primary" 
                                                            block 
                                                            icon={<AimOutlined />} 
                                                            className={`radar-pulse-btn ${radarActive ? 'radar-active' : ''}`}
                                                            onClick={triggerRouteOptimization}
                                                            style={{ 
                                                                background: 'linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%)', 
                                                                borderColor: 'transparent',
                                                                height: '42px',
                                                                fontWeight: 'bold',
                                                                fontSize: '13px',
                                                                borderRadius: '8px'
                                                            }}
                                                        >
                                                            Engage Instant Drone Dispatch & Route Optimization 🛰️
                                                        </Button>
                                                    </Card>

                                                </div>

                                                {/* Right Column (Span 3): Escrow Active, System Status Dials */}
                                                <div style={{ gridColumn: 'span 3', display: 'flex', flexDirection: 'column', gap: '20px' }}>
                                                    
                                                    {/* ACTIVE CART SUBTOTAL CARD */}
                                                    <Card 
                                                        className="premium-card"
                                                        style={{ 
                                                            border: '2px solid #2563eb', 
                                                            background: 'rgba(37, 99, 235, 0.03)',
                                                            position: 'relative',
                                                            overflow: 'hidden'
                                                        }}
                                                        title={<span style={{ fontWeight: 800, fontSize: '12px', color: '#64748b', letterSpacing: '0.5px' }}>ACTIVE CART SUBTOTAL</span>}
                                                    >
                                                        <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', fontFamily: 'Space Grotesk, sans-serif' }}>
                                                            <div style={{ display: 'flex', justify: 'space-between', borderBottom: '1.5px solid #cbd5e1', paddingBottom: '6px' }}>
                                                                <span style={{ fontSize: '11px', fontWeight: 'bold', color: '#64748b', textTransform: 'uppercase' }}>Client Enterprise:</span>
                                                                <strong style={{ fontSize: '12.5px', color: '#1e3a8a' }}>{selectedOrderObj.client}</strong>
                                                            </div>
                                                            <div style={{ display: 'flex', justify: 'space-between', borderBottom: '1.5px solid #cbd5e1', paddingBottom: '6px' }}>
                                                                <span style={{ fontSize: '11px', fontWeight: 'bold', color: '#64748b', textTransform: 'uppercase' }}>Signed Capital:</span>
                                                                <strong style={{ fontSize: '12.5px', color: '#475569' }}>₹{selectedOrderObj.signed_capital ? selectedOrderObj.signed_capital.toLocaleString('en-IN') : '0'}.00</strong>
                                                            </div>
                                                            <div style={{ display: 'flex', justify: 'space-between', borderBottom: '1.5px solid #cbd5e1', paddingBottom: '6px' }}>
                                                                <span style={{ fontSize: '11px', fontWeight: 'bold', color: '#64748b', textTransform: 'uppercase' }}>Active Subtotal:</span>
                                                                <strong style={{ fontSize: '13px', color: '#dc2626' }}>- {selectedOrderObj.subtotal}</strong>
                                                            </div>
                                                            <div style={{ display: 'flex', justify: 'space-between', background: 'rgba(16, 185, 129, 0.08)', padding: '8px 10px', borderRadius: '6px', border: '1.5px solid #10b981', marginTop: '4px' }}>
                                                                <span style={{ fontSize: '11px', fontWeight: 'bold', color: '#047857', textTransform: 'uppercase' }}>Remaining Escrow:</span>
                                                                <strong style={{ fontSize: '14.5px', color: '#10b981', fontWeight: 900 }}>
                                                                    ₹{selectedOrderObj.signed_capital ? (selectedOrderObj.signed_capital - parseFloat(selectedOrderObj.subtotal.replace(/[^\d.]/g, ''))).toLocaleString('en-IN') : '0'}.00
                                                                </strong>
                                                            </div>
                                                            <div style={{ borderTop: '1px dashed #cbd5e1', marginTop: '6px', paddingTop: '8px', fontSize: '12px', fontWeight: 'bold', color: '#1e293b', textAlign: 'center' }}>
                                                                📦 {selectedOrderObj.asset}
                                                            </div>
                                                            <div style={{ fontSize: '10.5px', color: '#64748b', textAlign: 'center', marginTop: '-2px' }}>
                                                                {selectedOrderObj.item_text}
                                                            </div>
                                                        </div>
                                                    </Card>

                                                    {/* SESSION AUDIT & ORDER PLACEMENT LEDGER PREVIEW */}
                                                    <Card 
                                                        className="premium-card"
                                                        title={<span style={{ fontWeight: 800, fontSize: '13px', color: '#1e3a8a', textTransform: 'uppercase', letterSpacing: '0.5px' }}>Session Audit Trail</span>}
                                                    >
                                                        <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', maxHeight: '190px', overflowY: 'auto', paddingRight: '4px' }}>
                                                            {auditLogs.map(log => (
                                                                <div key={log.id} style={{ display: 'flex', gap: '6px', alignItems: 'flex-start', borderBottom: '1px solid #e2e8f0', paddingBottom: '6px', fontSize: '11px', color: '#475569' }}>
                                                                    <Badge status={log.type} style={{ marginTop: '3px' }} />
                                                                    <div style={{ wordBreak: 'break-word', lineHeight: '1.3' }}>{log.text}</div>
                                                                </div>
                                                            ))}
                                                        </div>
                                                        <Button block type="dashed" style={{ marginTop: '12px', fontSize: '11.5px', fontWeight: 'bold' }} onClick={() => { setCurrentTab('ledger'); setLedgerFilter('all'); }}>
                                                            View Full Session Audit Ledger 🔍
                                                        </Button>
                                                    </Card>

                                                    {/* DOCK TELEMETRY DIALS */}
                                                    <Card 
                                                        className="premium-card"
                                                        title={<span style={{ fontWeight: 800, fontSize: '13px', color: '#1e3a8a', textTransform: 'uppercase', letterSpacing: '0.5px' }}>System Health</span>}
                                                    >
                                                        <div className="health-metrics-row">
                                                            <div className="metric-gauge-item">
                                                                <div className="gauge-svg-wrapper">
                                                                    <svg viewBox="0 0 36 36" style={{ width: '56px', height: '56px' }}>
                                                                        <path d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#f1f5f9" strokeWidth="3"/>
                                                                        <path d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#10b981" strokeWidth="3" strokeDasharray="98, 100"/>
                                                                    </svg>
                                                                    <div className="gauge-value-text" style={{ fontSize: '11.5px' }}>98%</div>
                                                                </div>
                                                                <div className="gauge-label">Uptime</div>
                                                            </div>
                                                            
                                                            <div className="metric-gauge-item">
                                                                <div className="gauge-svg-wrapper">
                                                                    <svg viewBox="0 0 36 36" style={{ width: '56px', height: '56px' }}>
                                                                        <path d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#f1f5f9" strokeWidth="3"/>
                                                                        <path d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#2563eb" strokeWidth="3" strokeDasharray="88, 100"/>
                                                                    </svg>
                                                                    <div className="gauge-value-text" style={{ fontSize: '11px' }}>12ms</div>
                                                                </div>
                                                                <div className="gauge-label">Latency</div>
                                                            </div>

                                                            <div className="metric-gauge-item">
                                                                <div className="gauge-svg-wrapper">
                                                                    <svg viewBox="0 0 36 36" style={{ width: '56px', height: '56px' }}>
                                                                        <path d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#f1f5f9" strokeWidth="3"/>
                                                                        <path d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#f59e0b" strokeWidth="3" strokeDasharray={`${55 + getSelectedHubsCount() * 5}, 100`}/>
                                                                    </svg>
                                                                    <div className="gauge-value-text" style={{ fontSize: '12px' }}>{12 + getSelectedHubsCount()}</div>
                                                                </div>
                                                                <div className="gauge-label">Dispatches</div>
                                                            </div>
                                                        </div>
                                                    </Card>

                                                </div>

                                            </div>
                                        </div>
                                    )}

                                    {/* FULL LOG HISTORY LEDGER VIEW (ADMIN MODE) */}
                                    {currentTab === 'ledger' && (
                                        <Card className="premium-card">
                                            
                                            {/* HIGH TECH HEADERS */}
                                            <div style={{ display: 'flex', justify: 'space-between', alignItems: 'center', borderBottom: '2px solid #e2e8f0', paddingBottom: '15px', marginBottom: '20px' }}>
                                                <div>
                                                    <h2 style={{ fontSize: '20px', fontWeight: 800, color: '#0f172a', fontFamily: "'Outfit', sans-serif" }}>
                                                        Relational Log History Ledger
                                                    </h2>
                                                    <span style={{ fontSize: '11px', color: '#64748b' }}>Administrative Audit Module • Real-Time Database Tracking</span>
                                                </div>
                                                
                                                <div style={{ display: 'flex', gap: '15px', alignItems: 'center' }}>
                                                    <Radio.Group value={ledgerFilter} onChange={e => setLedgerFilter(e.target.value)} size="small">
                                                        <Radio.Button value="all">Global Logs</Radio.Button>
                                                        <Radio.Button value="contract">Contracts (Token Grants)</Radio.Button>
                                                        <Radio.Button value="routine">Routine Checkouts</Radio.Button>
                                                    </Radio.Group>
                                                    <Button icon={<ReloadOutlined />} onClick={fetchDatabaseLedger}>Refresh Ledger</Button>
                                                </div>
                                            </div>

                                            {/* CONSOLIDATED SESSION AUDIT & ORDER PLACEMENT LEDGER VIEW */}
                                            <Card 
                                                style={{ border: '2px solid #e2e8f0', borderRadius: '8px', background: '#f8fafc', marginBottom: '20px' }}
                                                title={<span style={{ fontWeight: 800, fontSize: '13.5px', color: '#1e3a8a', textTransform: 'uppercase', letterSpacing: '0.5px' }}>Session Audit & Order Placement Ledger (Consolidated SQL View)</span>}
                                            >
                                                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', maxHeight: '350px', overflowY: 'auto', paddingRight: '5px' }}>
                                                    {auditLogs.map(log => (
                                                        <div key={log.id} style={{ display: 'flex', gap: '8px', alignItems: 'center', background: '#ffffff', border: '1px solid #cbd5e1', borderRadius: '6px', padding: '12px 15px', boxShadow: 'inset 0 1px 3px rgba(0,0,0,0.02)' }}>
                                                            <Badge status={log.type} />
                                                            <div style={{ fontSize: '11.5px', fontWeight: 'bold', color: '#0f172a', fontFamily: 'Space Grotesk, sans-serif', width: '130px', borderRight: '1.5px solid #cbd5e1' }}>
                                                                {log.type === 'success' ? '✓ USER AUTHED' : '⚠️ AUTO-ROUTE'}
                                                            </div>
                                                            <div style={{ fontSize: '12px', color: '#475569', flex: 1, paddingLeft: '10px' }}>
                                                                {log.text}
                                                            </div>
                                                        </div>
                                                    ))}
                                                </div>
                                            </Card>

                                            {/* DATABASE TRANSACTIONS TABLE */}
                                            <h3 style={{ fontSize: '15px', fontWeight: 800, color: '#1e3a8a', marginBottom: '12px', borderLeft: '3px solid #1e3a8a', paddingLeft: '8px', fontFamily: "'Outfit', sans-serif" }}>
                                                Database Relational Transaction Records (PostgreSQL 17)
                                            </h3>

                                            <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
                                                {(() => {
                                                    let records = databaseLedgerLogs;
                                                    
                                                    // Flat joined rows grouped by order_id
                                                    const groupedMap = {};
                                                    records.forEach(row => {
                                                        if (!groupedMap[row.order_id]) {
                                                            groupedMap[row.order_id] = {
                                                                order_id: row.order_id,
                                                                customer_name: row.customer_name,
                                                                shipping_address: row.shipping_address,
                                                                payment_method: row.payment_method,
                                                                order_status: row.order_status,
                                                                total_amount: row.total_amount,
                                                                ordered_at: row.ordered_at,
                                                                active_sla_tier: row.active_sla_tier,
                                                                contact_phone: row.contact_phone,
                                                                items: []
                                                            };
                                                        }
                                                        if (row.product_id) {
                                                            groupedMap[row.order_id].items.push({
                                                                product_id: row.product_id,
                                                                product_name: row.product_name,
                                                                quantity: row.quantity,
                                                                price_at_purchase: row.price_at_purchase,
                                                                is_redundancy_gift: row.is_redundancy_gift
                                                            });
                                                        }
                                                    });

                                                    let orders = Object.values(groupedMap).sort((a,b) => b.order_id - a.order_id);
                                                    
                                                    // Apply filter
                                                    if (ledgerFilter === 'contract') {
                                                        orders = orders.filter(o => o.payment_method === 'ESCROW_TOKEN_GRANT');
                                                    } else if (ledgerFilter === 'routine') {
                                                        orders = orders.filter(o => o.payment_method !== 'ESCROW_TOKEN_GRANT');
                                                    }

                                                    if (orders.length === 0) {
                                                        return <div style={{ padding: '40px', color: '#64748b', textAlign: 'center' }}>No transactional records matched.</div>;
                                                    }

                                                    return orders.map(order => {
                                                        const isCriticalEscrow = order.payment_method === 'ESCROW_TOKEN_GRANT' && order.order_status === 'CRITICAL_PRIORITY_DISPATCH';
                                                        const isDelivered = order.order_status === 'Delivered';
                                                        const isClosed = order.order_status === 'Escrow Released & SLA Settled';
                                                        const isCancelable = order.order_status === 'Ordered' || order.order_status === 'Pending Delivery Settlement' || order.order_status === 'CRITICAL_PRIORITY_DISPATCH';
                                                        const isDeliverable = isCancelable;

                                                        return (
                                                            <div key={order.order_id} style={{ border: '1.5px solid #cbd5e1', borderRadius: '8px', overflow: 'hidden', boxShadow: '0 2px 8px rgba(0,0,0,0.02)' }}>
                                                                
                                                                {/* HIGH TECH HEADER ROW */}
                                                                <div style={{ display: 'flex', justify: 'space-between', background: '#f8fafc', padding: '10px 15px', borderBottom: '1px solid #cbd5e1', fontSize: '11px', color: '#64748b', fontWeight: 'bold' }}>
                                                                    <div>TX DATE: {new Date(order.ordered_at).toLocaleString()}</div>
                                                                    <div>LEDGER ID: #GC-{order.order_id}</div>
                                                                    <div style={{ color: '#10b981' }}>SLOT TOTAL: ₹{parseFloat(order.total_amount).toFixed(2)}</div>
                                                                </div>

                                                                <div style={{ padding: '15px', position: 'relative' }}>
                                                                    
                                                                    {/* Closed stamp watermarks */}
                                                                    {isClosed && <div className="watermark-closed">CLOSED</div>}

                                                                    <div style={{ fontSize: '13.5px', marginBottom: '10px' }}>
                                                                        B2B Account Client: <strong>{order.customer_name}</strong> | SLA Tier: <span style={{ color: '#2563eb', fontWeight: 'bold' }}>{order.active_sla_tier || 'Standard SLA'}</span>
                                                                    </div>

                                                                    {/* TEXT SEPARATOR & WATERMARK DETAILS */}
                                                                    <div style={{ background: '#f1f5f9', border: '1px solid #e2e8f0', borderRadius: '6px', padding: '10px 15px', marginBottom: '12px' }}>
                                                                        <div style={{ fontSize: '10.5px', color: '#64748b', fontWeight: 'bold', textTransform: 'uppercase', marginBottom: '4px' }}>Linked PostgreSQL Records:</div>
                                                                        <ul style={{ listStyleType: 'none', paddingLeft: 0, margin: 0 }}>
                                                                            {order.items.map(item => (
                                                                                <li key={item.product_id} style={{ display: 'flex', justifyContent: 'space-between', fontSize: '12.5px', fontWeight: 'bold', margin: '4px 0' }}>
                                                                                    <span>📦 {item.product_name} (x{item.quantity}) {item.is_redundancy_gift && <Tag color="green" style={{ fontSize: '9px', marginLeft: '5px' }}>Redundancy spare Failsafe</Tag>}</span>
                                                                                    <span style={{ color: item.is_redundancy_gift ? '#10b981' : '#0f172a' }}>
                                                                                        {item.is_redundancy_gift ? '₹0.00' : `₹${parseFloat(item.price_at_purchase).toFixed(2)}`}
                                                                                    </span>
                                                                                </li>
                                                                            ))}
                                                                        </ul>
                                                                    </div>

                                                                    <div style={{ fontSize: '12px', color: '#475569', marginBottom: '10px' }}>
                                                                        <div>Logistics Address: <strong>{order.shipping_address}</strong></div>
                                                                        <div style={{ marginTop: '2px' }}>Gateway Route: <strong>{order.payment_method}</strong></div>
                                                                    </div>

                                                                    {/* BADGES AND STATE HANDLERS */}
                                                                    <div style={{ display: 'flex', justify: 'space-between', alignItems: 'center', borderTop: '1px dashed #cbd5e1', paddingTop: '12px', flexWrap: 'wrap', gap: '10px' }}>
                                                                        <Tag color={isClosed ? 'blue' : isDelivered ? 'green' : 'gold'} style={{ fontWeight: 'bold' }}>
                                                                            {order.order_status}
                                                                        </Tag>
                                                                        
                                                                        <div style={{ display: 'flex', gap: '8px' }}>
                                                                            {isDeliverable && (
                                                                                <Button size="small" type="primary" style={{ background: '#1e40af', borderColor: '#1e40af' }} onClick={() => executeLogisticsMoveState(order.order_id)}>
                                                                                    🚚 Move State Level
                                                                                </Button>
                                                                            )}
                                                                            {isCancelable && (
                                                                                <Button size="small" danger onClick={() => executeOrderCancelAdmin(order.order_id)}>
                                                                                    🛑 Cancel Order
                                                                                </Button>
                                                                            )}
                                                                            {isDelivered && (
                                                                                <Button size="small" type="primary" style={{ background: '#10b981', borderColor: '#10b981' }} onClick={() => triggerDeliveryAcknowledgment(order.order_id)}>
                                                                                    ✍️ Acknowledge Secure Delivery & Release Escrow
                                                                                </Button>
                                                                            )}
                                                                        </div>
                                                                    </div>

                                                                </div>
                                                            </div>
                                                        );
                                                    });
                                                })()}
                                            </div>
                                        </Card>
                                    )}
                                </div>
                            )}

                        </Content>

                        {/* GIZMO CHAT WIDGET & FLOATING TRIGGERS */}
                        <GizmoWidget />

                        {/* SIDE DRAWER FOR CART */}
                        <Drawer
                            title="Active Basket Modules"
                            placement="right"
                            onClose={() => setCartOpen(false)}
                            open={cartOpen}
                            width={340}
                            footer={
                                <div style={{ borderTop: '1.5px solid #e2e8f0', paddingTop: '15px' }}>
                                    <div style={{ display: 'flex', justify: 'space-between', fontWeight: 'bold', fontSize: '15px', color: '#0f172a', marginBottom: '15px' }}>
                                        <span>Total Invoiced:</span>
                                        <span style={{ color: '#10b981' }}>
                                            ₹{Object.keys(basket).reduce((acc, pid) => {
                                                const prod = catalogProducts.find(p => p.product_id === parseInt(pid));
                                                return acc + (prod ? prod.price * basket[pid] : 0);
                                            }, 0).toFixed(2)}
                                        </span>
                                    </div>
                                    <Button 
                                        type="primary" 
                                        block 
                                        size="large" 
                                        disabled={totalBasketItems === 0}
                                        onClick={() => { setCartOpen(false); setCurrentTab('checkout'); }}
                                        style={{ background: '#1e40af', borderColor: '#1e40af', fontWeight: 'bold' }}
                                    >
                                        Proceed to Checkout
                                    </Button>
                                </div>
                            }
                        >
                            {totalBasketItems === 0 ? (
                                <div style={{ textAlign: 'center', padding: '40px 0', color: '#64748b' }}>Basket empty.</div>
                            ) : (
                                <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                    {Object.keys(basket).map(pid => {
                                        const id = parseInt(pid);
                                        const qty = basket[id];
                                        const prod = catalogProducts.find(p => p.product_id === id);
                                        if (!prod) return null;
                                        return (
                                            <div key={id} style={{ display: 'flex', justify: 'space-between', alignItems: 'center', borderBottom: '1px solid #e2e8f0', paddingBottom: '10px' }}>
                                                <div style={{ maxWidth: '180px' }}>
                                                    <div style={{ fontWeight: 'bold', fontSize: '13px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{prod.name}</div>
                                                    <span style={{ fontSize: '11px', color: '#64748b' }}>Qty: {qty} • ₹{parseFloat(prod.price).toFixed(2)}</span>
                                                </div>
                                                <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                                                    <Button danger size="small" shape="circle" icon={<CloseOutlined style={{ fontSize: '10px' }} />} onClick={() => removeFromCart(id)} />
                                                    <strong style={{ fontSize: '13px' }}>₹{(prod.price * qty).toFixed(2)}</strong>
                                                </div>
                                            </div>
                                        );
                                    })}
                                </div>
                            )}
                        </Drawer>

                        {/* SIDE DRAWER FOR WISHLIST */}
                        <Drawer
                            title="Your Bookmarked Wishlist"
                            placement="right"
                            onClose={() => setWishlistOpen(false)}
                            open={wishlistOpen}
                            width={340}
                        >
                            {wishlist.length === 0 ? (
                                <div style={{ textAlign: 'center', padding: '40px 0', color: '#64748b' }}>No bookmarked items.</div>
                            ) : (
                                <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                    {wishlist.map(item => (
                                        <div key={item.product_id} style={{ borderBottom: '1px solid #e2e8f0', paddingBottom: '12px' }}>
                                            <div style={{ fontWeight: 'bold', fontSize: '13px', marginBottom: '4px' }}>{item.name}</div>
                                            <div style={{ display: 'flex', justify: 'space-between', alignItems: 'center' }}>
                                                <span style={{ color: '#10b981', fontWeight: 'bold', fontSize: '13px' }}>₹{parseFloat(item.price).toFixed(2)}</span>
                                                <div style={{ display: 'flex', gap: '5px' }}>
                                                    <Button type="primary" size="small" style={{ background: '#1e40af', borderColor: '#1e40af', fontSize: '10.5px' }} onClick={() => moveWishlistToCart(item)}>
                                                        To Cart
                                                    </Button>
                                                    <Button danger size="small" icon={<CloseOutlined style={{ fontSize: '9px' }} />} onClick={() => removeFromWishlist(item.product_id)} />
                                                </div>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            )}
                        </Drawer>

                        {/* STRESS TELEMETRY MODAL */}
                        <Modal
                            title={<span style={{ fontFamily: "'Outfit', sans-serif", fontWeight: 800 }}>Continuous Stress-Testing Telemetry</span>}
                            open={stressModalOpen}
                            onCancel={() => setStressModalOpen(false)}
                            footer={null}
                            width={450}
                        >
                            {selectedStressProduct && (
                                <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                    <div style={{ background: 'rgba(37, 99, 235, 0.05)', border: '1.5px solid #2563eb', padding: '10px 15px', borderRadius: '6px', fontSize: '12.5px', color: '#1e40af' }}>
                                        🎯 Target Unit: <strong>{selectedStressProduct.name}</strong><br />
                                        ⚠️ Safety Boundaries: Temp limit: <strong>{selectedStressProduct.max_temp_celsius}°C</strong> | Volt limit: <strong>{selectedStressProduct.max_voltage}V</strong>
                                    </div>
                                    
                                    <div>
                                        <label style={{ fontWeight: 'bold', fontSize: '12px', display: 'block', marginBottom: '4px' }}>Continuous Operating Temperature: <span style={{ color: '#2563eb' }}>{stressTemp}°C</span></label>
                                        <input type="range" min="-40" max="200" value={stressTemp} onChange={e => setStressTemp(e.target.value)} style={{ width: '100%' }} />
                                    </div>

                                    <div>
                                        <label style={{ fontWeight: 'bold', fontSize: '12px', display: 'block', marginBottom: '4px' }}>Continuous Runtime Stress: <span style={{ color: '#2563eb' }}>{stressHours} Hours</span></label>
                                        <input type="range" min="1" max="10000" value={stressHours} onChange={e => setStressHours(e.target.value)} style={{ width: '100%' }} />
                                    </div>

                                    <Button type="primary" block loading={stressLoading} onClick={runStressTelemetry} style={{ background: '#1e40af', borderColor: '#1e40af', fontWeight: 'bold', height: '40px' }}>
                                        Run Mathematical Stress Telemetry
                                    </Button>

                                    {stressResult && (
                                        <div style={{ background: '#f8fafc', border: '1.5px solid #cbd5e1', borderRadius: '8px', padding: '15px', textAlign: 'center', marginTop: '10px' }}>
                                            <h4 style={{ fontSize: '13px', fontWeight: 'bold', color: '#475569', textTransform: 'uppercase', marginBottom: '6px' }}>Simulation Analysis Complete</h4>
                                            <div style={{ fontSize: '32px', fontWeight: 900, color: stressResult.assessment === 'PASS' ? '#10b981' : '#dc2626', fontFamily: "'Space Grotesk', sans-serif", margin: '5px 0' }}>
                                                {stressResult.safety_score}%
                                            </div>
                                            <div style={{ fontSize: '11px', color: '#64748b', marginBottom: '10px' }}>
                                                Tested under {stressResult.temperature_tested}°C continuous acceleration over {stressResult.runtime_tested} hours.
                                            </div>
                                            <Tag color={stressResult.assessment === 'PASS' ? 'green' : 'red'} style={{ fontWeight: 'bold', fontSize: '11px', padding: '3px 8px' }}>
                                                ASSESSMENT: {stressResult.assessment}
                                            </Tag>
                                        </div>
                                    )}
                                </div>
                            )}
                        </Modal>

                        <Footer style={{ textAlign: 'center', fontSize: '11.5px', color: '#64748b', borderTop: '1px solid #e2e8f0', background: '#ffffff', padding: '15px 0' }}>
                            gadget.cart • Powered by PostgreSQL 17 & FastAPI • Enterprise Hardware Provisioning System Core
                        </Footer>
                    </Layout>
                </ConfigProvider>
            );

            // HELPER: Toggle checked hubs in admin dashboard state
            function toggleHubInState(hubId) {
                setContractOrders(prev => {
                    const order = prev[selectedOrderId];
                    if (!order) return prev;
                    
                    const updatedHubs = order.hubs.map(h => {
                        if (h.id === hubId) return { ...h, selected: !h.selected };
                        return h;
                    });
                    
                    return {
                        ...prev,
                        [selectedOrderId]: { ...order, hubs: updatedHubs }
                    };
                });
            }

            // HELPER COMPONENT: Renders interactive Vector SVG Map in admin dashboard
            function VectorMap({ order, selectedHubId }) {
                if (!order || !order.clientPin) return null;
                const client = order.clientPin;
                const hubs = order.hubs || [];
                
                return (
                    <svg style={{ width: '100%', height: '100%', display: 'block' }}>
                        <defs>
                            <filter id="glow-blue" x="-20%" y="-20%" width="140%" height="140%">
                                <feGaussianBlur stdDeviation="3" result="blur" />
                                <feComposite in="SourceGraphic" in2="blur" operator="over" />
                            </filter>
                            <filter id="glow-green" x="-20%" y="-20%" width="140%" height="140%">
                                <feGaussianBlur stdDeviation="3" result="blur" />
                                <feComposite in="SourceGraphic" in2="blur" operator="over" />
                            </filter>
                            <style>{`
                                @keyframes routeFlow {
                                    from { stroke-dashoffset: 100; }
                                    to { stroke-dashoffset: 0; }
                                }
                                @keyframes pulseMarker {
                                    0% { transform: scale(0.9); opacity: 0.7; }
                                    50% { transform: scale(1.1); opacity: 1; }
                                    100% { transform: scale(0.9); opacity: 0.7; }
                                }
                            `}</style>
                        </defs>
                        
                        {/* Map Grid */}
                        <rect width="100%" height="100%" fill="#fafafa" />
                        <g stroke="#f1f5f9" strokeWidth="1">
                            <line x1="0" y1="25" x2="480" y2="25" />
                            <line x1="0" y1="50" x2="480" y2="50" />
                            <line x1="0" y1="75" x2="480" y2="75" />
                            <line x1="0" y1="100" x2="480" y2="100" />
                            <line x1="0" y1="125" x2="480" y2="125" />
                            <line x1="25" y1="0" x2="25" y2="150" />
                            <line x1="50" y1="0" x2="50" y2="150" />
                            <line x1="75" y1="0" x2="75" y2="150" />
                            <line x1="100" y1="0" x2="100" y2="150" />
                            <line x1="125" y1="0" x2="125" y2="150" />
                            <line x1="150" y1="0" x2="150" y2="150" />
                            <line x1="175" y1="0" x2="175" y2="150" />
                            <line x1="200" y1="0" x2="200" y2="150" />
                            <line x1="225" y1="0" x2="225" y2="150" />
                            <line x1="250" y1="0" x2="250" y2="150" />
                        </g>

                        {/* Draw leg routes */}
                        {hubs.map(hub => {
                            const isSelected = hub.selected;
                            const isHighlighted = hub.id === selectedHubId;
                            
                            return (
                                <g key={hub.id}>
                                    {/* Leg 1: HQ to Vendor (orange/dashed) */}
                                    <path 
                                        d={`M 40 35 Q ${(40 + hub.cx)/2 - 15} ${(35 + hub.cy)/2 - 15} ${hub.cx} ${hub.cy}`} 
                                        fill="none"
                                        stroke={isSelected ? '#f59e0b' : '#cbd5e1'}
                                        strokeWidth={isHighlighted ? '2.5' : isSelected ? '1.8' : '1'}
                                        strokeDasharray="4,4"
                                        style={{ transition: 'all 0.3s ease', animation: isSelected ? 'routeFlow 12s linear infinite' : 'none' }}
                                    />
                                    {/* Leg 2: Vendor to Client (blue/dashed) */}
                                    <path 
                                        d={`M ${hub.cx} ${hub.cy} Q ${(client.cx + hub.cx)/2 + 10} ${(client.cy + hub.cy)/2 - 10} ${client.cx} ${client.cy}`} 
                                        fill="none"
                                        stroke={isSelected ? '#2563eb' : '#cbd5e1'}
                                        strokeWidth={isHighlighted ? '3' : isSelected ? '2' : '1'}
                                        strokeDasharray={isSelected ? '5,5' : '4,4'}
                                        filter={isHighlighted ? 'url(#glow-blue)' : 'none'}
                                        style={{ transition: 'all 0.3s ease', animation: isSelected ? 'routeFlow 10s linear infinite' : 'none' }}
                                    />
                                </g>
                            );
                        })}

                        {/* 8th Mile HQ pin */}
                        <g transform="translate(40, 35)">
                            <circle r="7" fill="#ef4444" style={{ animation: 'pulseMarker 2s infinite', transformOrigin: 'center' }} />
                            <circle r="3" fill="#ffffff" />
                            <text x="10" y="3" fontFamily="Space Grotesk" fontWeight="bold" fontSize="8" fill="#b91c1c">8th Mile HQ</text>
                        </g>

                        {/* Client Pin */}
                        <g transform={`translate(${client.cx}, ${client.cy})`}>
                            <circle r="7" fill="#10b981" filter="url(#glow-green)" style={{ animation: 'pulseMarker 1.5s infinite', transformOrigin: 'center' }} />
                            <circle r="3" fill="#ffffff" />
                            <text y="-11" fontFamily="Space Grotesk" fontWeight="bold" fontSize="8" fill="#047857" textAnchor="middle">Client Destination</text>
                        </g>

                        {/* Vendor Hub Pins */}
                        {hubs.map((hub, idx) => {
                            const isSelected = hub.selected;
                            const isHighlighted = hub.id === selectedHubId;
                            const markerColor = isHighlighted ? '#ef4444' : isSelected ? '#f59e0b' : '#94a3b8';
                            const hubLetter = String.fromCharCode(65 + idx);
                            
                            return (
                                <g key={hub.id} transform={`translate(${hub.cx}, ${hub.cy})`} style={{ cursor: 'pointer' }}>
                                    <circle r="5" fill={markerColor} style={{ transition: 'fill 0.3s' }} />
                                    <circle r="2" fill="#ffffff" />
                                    <text y="12" fontFamily="Space Grotesk" fontWeight="600" fontSize="7.5" fill="#475569" textAnchor="middle">Hub {hubLetter}</text>
                                </g>
                            );
                        })}
                    </svg>
                );
            }

            // HELPER COMPONENT: Auth and login gate
            function LoginHUD({ onLoginSuccess }) {
                const [authMode, setAuthMode] = useState('client'); // 'client' or 'admin'
                const [username, setUsername] = useState('');
                const [password, setPassword] = useState('');
                const [adminSecret, setAdminSecret] = useState('');
                const [loginLoading, setLoginLoading] = useState(false);

                // Workstation password recovery bypass
                const handleForgotPassword = () => {
                    const user = prompt("🔒 WORKSTATION PASSWORD RECOVERY NODE:\nEnter username to map credentials:");
                    if (!user) return;
                    
                    const trimmed = user.trim();
                    if (trimmed === "Krithika D.V" || trimmed === "janu" || trimmed === "geethac.h") {
                        alert(`✓ Seeded Operator Node detected!\n\n🔑 Primary Passkey: password123`);
                    } else {
                        alert(`❌ Username "${trimmed}" is not initialized in standard local registry pools.`);
                    }
                };

                const handleLoginSubmit = async () => {
                    if (authMode === 'client') {
                        if (!username || !password) {
                            message.error("Please enter operational username and passkey.");
                            return;
                        }
                        if (username.toLowerCase() === 'admin') {
                            message.error("Security Overrides Blocked: Please log in via secure Command Center gate.");
                            return;
                        }

                        // Local seeder check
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
                        }
                    } else {
                        if (!username || !password || !adminSecret) {
                            message.error("Please complete all Command Center passkey nodes.");
                            return;
                        }
                        setLoginLoading(true);
                        try {
                            const response = await fetch(`${API_URL}/admin/auth`, {
                                method: 'POST',
                                headers: { 'Content-Type': 'application/json' },
                                body: JSON.stringify({ username, password, master_secret_key: adminSecret })
                            });
                            if (response.ok) {
                                localStorage.setItem("active_operator_session_token", "admin");
                                localStorage.setItem("active_operator_role", "admin");
                                localStorage.setItem("permission_tier", "admin");
                                localStorage.setItem("admin_secret_key", adminSecret);
                                message.success("✓ ADMIN MASTER AUTHENTICATION GRANTED.");
                                onLoginSuccess("admin", "admin");
                            } else {
                                const err = await response.json();
                                message.error(err.detail || "Secret keys invalid. Access Denied.");
                            }
                        } catch (e) {
                            message.error("Network dropped during system passkey audit.");
                        } finally {
                            setLoginLoading(false);
                        }
                    }
                };

                return (
                    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: '60vh', padding: '20px' }}>
                        <Card className="premium-card" style={{ width: '420px', padding: '15px' }}>
                            <div style={{ textAlign: 'center', marginBottom: '25px' }}>
                                <h2 style={{ fontSize: '24px', fontWeight: 800, color: '#1e40af', fontFamily: "'Outfit', sans-serif" }}>
                                    gadget<span style={{ color: '#0f172a' }}>.cart</span>
                                </h2>
                                <p style={{ color: '#64748b', fontSize: '12.5px', marginTop: '4px' }}>
                                    B2B Hardware Logistics & Simulation Engine Portal
                                </p>
                            </div>

                            {/* AUTHENTICATION PORTAL SEGREGATION BUTTONS */}
                            <div style={{ display: 'flex', border: '1.5px solid #cbd5e1', borderRadius: '8px', overflow: 'hidden', marginBottom: '20px', background: '#f8fafc' }}>
                                <Button 
                                    type="text" 
                                    style={{ flex: 1, height: '40px', background: authMode === 'client' ? '#1e40af' : 'transparent', color: authMode === 'client' ? '#ffffff' : '#475569', borderRadius: 0, fontWeight: 'bold' }}
                                    onClick={() => setAuthMode('client')}
                                >
                                    🌐 Client Portal
                                </Button>
                                <Button 
                                    type="text" 
                                    style={{ flex: 1, height: '40px', background: authMode === 'admin' ? '#1e40af' : 'transparent', color: authMode === 'admin' ? '#ffffff' : '#475569', borderRadius: 0, fontWeight: 'bold' }}
                                    onClick={() => setAuthMode('admin')}
                                >
                                    🔐 Command Center
                                </Button>
                            </div>

                            <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                {authMode === 'client' ? (
                                    <>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>Consignee Username*</label>
                                            <Input placeholder="Enter username (try 'Krithika D.V' or 'janu')" value={username} onChange={e => setUsername(e.target.value)} />
                                        </div>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>Consignee Password*</label>
                                            <Input.Password placeholder="••••••••" value={password} onChange={e => setPassword(e.target.value)} onKeyDown={e => e.key === 'Enter' && handleLoginSubmit()} />
                                        </div>
                                    </>
                                ) : (
                                    <>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>Admin Command Username*</label>
                                            <Input placeholder="admin" value={username} onChange={e => setUsername(e.target.value)} />
                                        </div>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>Command Passkey*</label>
                                            <Input.Password placeholder="••••••••" value={password} onChange={e => setPassword(e.target.value)} />
                                        </div>
                                        <div>
                                            <label style={{ fontWeight: 'bold', fontSize: '11.5px', color: '#475569', display: 'block', marginBottom: '4px' }}>Master Admin Secret Key*</label>
                                            <Input.Password placeholder="Enter GADGET-CART-SYSADMIN-GLOBAL-2026 key" value={adminSecret} onChange={e => setAdminSecret(e.target.value)} onKeyDown={e => e.key === 'Enter' && handleLoginSubmit()} />
                                        </div>
                                    </>
                                )}

                                <span style={{ color: '#2563eb', fontSize: '12px', fontWeight: 'bold', textDecoration: 'underline', cursor: 'pointer', alignSelf: 'flex-start' }} onClick={handleForgotPassword}>
                                    Forgot password? Recovery channel
                                </span>

                                <Button type="primary" size="large" block loading={loginLoading} onClick={handleLoginSubmit} style={{ background: '#1e40af', borderColor: '#1e40af', fontWeight: 'bold', height: '44px', marginTop: '5px' }}>
                                    Login Operator Node
                                </Button>
                            </div>
                        </Card>
                    </div>
                );
            }

            // HELPER COMPONENT: Gizmo floating chatbot widget
            function GizmoWidget() {
                const [chatOpen, setChatOpen] = useState(false);
                const [messages, setMessages] = useState([
                    { sender: 'bot', text: "Hello! I am **Gizmo**, your gadget.cart B2B Technical AI Assistant. Ask me anything about prepaid escrow contracts, emergency failover tokens, critical SLAs, voltage ratings, or stress simulation specs!" }
                ]);
                const [chatInput, setChatInput] = useState('');
                const [botTyping, setBotTyping] = useState(false);
                const bodyRef = useRef(null);

                const handleSendMessage = async () => {
                    if (!chatInput.trim()) return;
                    const query = chatInput.trim();
                    setChatInput('');
                    setMessages(prev => [...prev, { sender: 'user', text: query }]);
                    setBotTyping(true);
                    
                    // scroll to bottom
                    setTimeout(() => { if (bodyRef.current) bodyRef.current.scrollTop = bodyRef.current.scrollHeight; }, 50);

                    try {
                        const response = await fetch(`${API_URL}/chat/assistant`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ message: query })
                        });
                        if (response.ok) {
                            const data = await response.json();
                            setMessages(prev => [...prev, { sender: 'bot', text: data.response }]);
                        } else {
                            setMessages(prev => [...prev, { sender: 'bot', text: "Sorry, I am facing network connection difficulties linking to my backend B2B processors. Please try again." }]);
                        }
                    } catch (e) {
                        setMessages(prev => [...prev, { sender: 'bot', text: "Error relaying query to B2B chat router node." }]);
                    } finally {
                        setBotTyping(false);
                        setTimeout(() => { if (bodyRef.current) bodyRef.current.scrollTop = bodyRef.current.scrollHeight; }, 50);
                    }
                };

                return (
                    <>
                        {/* FLOATING TRIGGER TAB BUTTON */}
                        {!chatOpen && (
                            <FloatButton
                                icon={<MessageOutlined style={{ color: '#ffffff' }} />}
                                type="primary"
                                style={{ right: 30, bottom: 30, background: '#1e40af', width: '56px', height: '56px' }}
                                onClick={() => setChatOpen(true)}
                                tooltip="Gizmo AI Telemetry Assistant"
                            />
                        )}

                        {/* EXPANDED INTERACTIVE CHAT WIDGET */}
                        {chatOpen && (
                            <div className="gizmo-chat-widget">
                                <div className="gizmo-chat-header" onClick={() => setChatOpen(false)}>
                                    <span>🤖 Gizmo AI assistant</span>
                                    <span>▼</span>
                                </div>
                                <div className="gizmo-chat-body" ref={bodyRef}>
                                    {messages.map((m, idx) => (
                                        <div key={idx} className={`gizmo-msg ${m.sender === 'user' ? 'gizmo-msg-user' : 'gizmo-msg-bot'}`}>
                                            <div dangerouslySetInnerHTML={{ __html: formatBotResponseText(m.text) }} />
                                        </div>
                                    ))}
                                    {botTyping && (
                                        <div className="gizmo-msg gizmo-msg-bot" style={{ fontStyle: 'italic', color: '#64748b' }}>
                                            Gizmo is generating telemetry data...
                                        </div>
                                    )}
                                </div>
                                <div className="gizmo-input-row">
                                    <Input 
                                        placeholder="Ask a technical/contract question..." 
                                        value={chatInput} 
                                        onChange={e => setChatInput(e.target.value)}
                                        onKeyDown={e => e.key === 'Enter' && handleSendMessage()}
                                    />
                                    <Button type="primary" onClick={handleSendMessage} style={{ background: '#1e40af', borderColor: '#1e40af' }}>
                                        Send
                                    </Button>
                                </div>
                            </div>
                        )}
                    </>
                );
            }

            // Simple text markdown replacement helpers
            function formatBotResponseText(text) {
                return text
                    .replace(/\n/g, '<br/>')
                    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                    .replace(/\*(.*?)\*/g, '<em>$1</em>')
                    .replace(/`([^`]+)`/g, '<code style="background:#f1f5f9; padding:2px 4px; border-radius:4px; font-weight:600;">$1</code>');
            }
        }

        // MOUNT APP INTO ROOT div Node
        const container = document.getElementById('react-root');
        const root = ReactDOM.createRoot(container);
        root.render(<App />);

    