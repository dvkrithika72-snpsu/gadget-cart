import re

def update_index_html():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add state variables for Modals
    state_injection = """
            const [ledgerFilter, setLedgerFilter] = useState('all'); // 'all', 'contract', 'routine'
            const [isCancelModalVisible, setIsCancelModalVisible] = useState(false);
            const [cancelOrderId, setCancelOrderId] = useState(null);
            const [cancelReason, setCancelReason] = useState('Ordered by mistake');
            
            const [isReviewModalVisible, setIsReviewModalVisible] = useState(false);
            const [reviewProductId, setReviewProductId] = useState(null);
            const [reviewRating, setReviewRating] = useState(5);
            const [reviewFeedback, setReviewFeedback] = useState('');
"""
    content = content.replace("const [ledgerFilter, setLedgerFilter] = useState('all'); // 'all', 'contract', 'routine'", state_injection)

    # 2. Add API Handlers for Cancel and Review
    api_handlers = """
            // --- Order Management API Handlers ---
            const handleCancelOrder = async () => {
                try {
                    const response = await fetch(`${API_URL}/orders/${cancelOrderId}/cancel?reason=${encodeURIComponent(cancelReason)}`, {
                        method: 'DELETE'
                    });
                    if (response.ok) {
                        message.success(`Order #GC-${cancelOrderId} successfully cancelled.`);
                        setIsCancelModalVisible(false);
                        fetchDatabaseLedger(); // Refresh
                    } else {
                        message.error("Failed to cancel order.");
                    }
                } catch (e) {
                    message.error("Network error during cancellation.");
                }
            };

            const handleSubmitReview = async () => {
                try {
                    const response = await fetch(`${API_URL}/reviews`, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            product_id: reviewProductId,
                            customer_name: activeUser,
                            rating_stars: reviewRating,
                            feedback_text: reviewFeedback
                        })
                    });
                    if (response.ok) {
                        message.success("Thank you! Your feedback has been recorded.");
                        setIsReviewModalVisible(false);
                        setReviewFeedback('');
                        setReviewRating(5);
                    } else {
                        message.error("Failed to submit feedback.");
                    }
                } catch (e) {
                    message.error("Network error submitting review.");
                }
            };
            
            const openCancelModal = (orderId) => {
                setCancelOrderId(orderId);
                setIsCancelModalVisible(true);
            };

            const openReviewModal = (productId) => {
                setReviewProductId(productId);
                setIsReviewModalVisible(true);
            };
            // ------------------------------------

            const fetchDatabaseLedger = async () => {
"""
    content = content.replace("const fetchDatabaseLedger = async () => {", api_handlers)

    # 3. Fix Ledger Filter in Client View + Add UI Elements (Tracking, Buttons)
    # The client view maps databaseLedgerLogs around line 1131
    target_client_map = """                                                {databaseLedgerLogs.length === 0 ? (
                                                    <div style={{ textAlign: 'center', padding: '40px', color: '#64748b' }}>
                                                        No transactional log records currently exist in the database ledger for client "{activeUser}".
                                                    </div>
                                                ) : (
                                                    databaseLedgerLogs.map(log => ("""

    replacement_client_map = """                                                {databaseLedgerLogs.length === 0 ? (
                                                    <div style={{ textAlign: 'center', padding: '40px', color: '#64748b' }}>
                                                        No transactional log records currently exist in the database ledger for client "{activeUser}".
                                                    </div>
                                                ) : (
                                                    databaseLedgerLogs.filter(log => {
                                                        if (ledgerFilter === 'contract') return log.payment_method === 'ESCROW_TOKEN_GRANT';
                                                        if (ledgerFilter === 'routine') return log.payment_method !== 'ESCROW_TOKEN_GRANT';
                                                        return true;
                                                    }).length === 0 ? (
                                                        <div style={{ textAlign: 'center', padding: '40px', color: '#64748b' }}>No transactional records matched this filter.</div>
                                                    ) :
                                                    databaseLedgerLogs.filter(log => {
                                                        if (ledgerFilter === 'contract') return log.payment_method === 'ESCROW_TOKEN_GRANT';
                                                        if (ledgerFilter === 'routine') return log.payment_method !== 'ESCROW_TOKEN_GRANT';
                                                        return true;
                                                    }).map(log => ("""
    content = content.replace(target_client_map, replacement_client_map)

    # 4. Add Buttons and Tracking UI in Client Card
    # Look for the rendering of Destination and Order Status
    target_card_footer = """                                                                    Destination: <strong>{log.shipping_address}</strong>
                                                                </div>
                                                                <div style={{ marginTop: '10px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                                                                    <Tag color={log.order_status === 'Delivered' ? 'green' : 'blue'}>{log.order_status}</Tag>
                                                                    {log.order_status === 'Delivered' && (
                                                                        <div style={{ fontSize: '12px', color: '#10b981', fontWeight: 'bold' }}>✓ SLA Verified</div>
                                                                    )}
                                                                </div>
                                                            </div>
                                                        </Card>"""
    
    replacement_card_footer = """                                                                    Destination: <strong>{log.shipping_address}</strong>
                                                                </div>
                                                                
                                                                {/* Order Tracking */}
                                                                <div style={{ margin: '15px 0' }}>
                                                                    <Steps size="small" current={log.order_status === 'Delivered' ? 3 : log.order_status === 'Cancelled' ? 0 : 1} status={log.order_status === 'Cancelled' ? 'error' : 'process'}>
                                                                        <Steps.Step title="Ordered" />
                                                                        <Steps.Step title={log.order_status === 'Cancelled' ? 'Cancelled' : 'Processing'} />
                                                                        <Steps.Step title="Delivered" />
                                                                    </Steps>
                                                                </div>
                                                                
                                                                <div style={{ marginTop: '10px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                                                                    <Tag color={log.order_status === 'Delivered' ? 'green' : log.order_status === 'Cancelled' ? 'red' : 'blue'}>{log.order_status}</Tag>
                                                                    <div style={{ display: 'flex', gap: '10px' }}>
                                                                        {(log.order_status === 'Ordered' || log.order_status === 'Pending Delivery Settlement' || log.order_status === 'CRITICAL_PRIORITY_DISPATCH') && (
                                                                            <Button size="small" danger onClick={() => openCancelModal(log.order_id)}>Cancel Order</Button>
                                                                        )}
                                                                        {log.order_status === 'Delivered' && (
                                                                            <>
                                                                                <div style={{ fontSize: '12px', color: '#10b981', fontWeight: 'bold', display: 'flex', alignItems: 'center', marginRight: '10px' }}>✓ SLA Verified</div>
                                                                                <Button size="small" type="primary" onClick={() => openReviewModal(log.product_id)}>Rate Product</Button>
                                                                            </>
                                                                        )}
                                                                    </div>
                                                                </div>
                                                            </div>
                                                        </Card>"""
    content = content.replace(target_card_footer, replacement_card_footer)

    # 5. Add Modals at the end of LedgerViewer
    target_modals_injection = """                            {/* IF LOGGED IN ADMIN - RENDER INDUSTRIAL PROVISIONING React DASHBOARD */}"""
    
    replacement_modals_injection = """
                            {/* CANCEL ORDER MODAL */}
                            <Modal title="Cancel Order" visible={isCancelModalVisible} onOk={handleCancelOrder} onCancel={() => setIsCancelModalVisible(false)} okText="Confirm Cancellation" okButtonProps={{ danger: true }}>
                                <p>Please select a reason for cancelling this order:</p>
                                <Select value={cancelReason} onChange={setCancelReason} style={{ width: '100%', marginTop: '10px' }}>
                                    <Select.Option value="Ordered by mistake">Ordered by mistake</Select.Option>
                                    <Select.Option value="Found cheaper alternative">Found cheaper alternative</Select.Option>
                                    <Select.Option value="Delivery taking too long">Delivery taking too long</Select.Option>
                                    <Select.Option value="Other">Other</Select.Option>
                                </Select>
                            </Modal>

                            {/* REVIEW MODAL */}
                            <Modal title="Rate & Review Product" visible={isReviewModalVisible} onOk={handleSubmitReview} onCancel={() => setIsReviewModalVisible(false)} okText="Submit Feedback">
                                <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                                    <div>
                                        <span style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>Rating:</span>
                                        <Rate value={reviewRating} onChange={setReviewRating} />
                                    </div>
                                    <div>
                                        <span style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>Feedback:</span>
                                        <Input.TextArea rows={4} value={reviewFeedback} onChange={(e) => setReviewFeedback(e.target.value)} placeholder="Write your feedback here..." />
                                    </div>
                                </div>
                            </Modal>

                            {/* IF LOGGED IN ADMIN - RENDER INDUSTRIAL PROVISIONING React DASHBOARD */}"""
    content = content.replace(target_modals_injection, replacement_modals_injection)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("UI successfully patched.")

update_index_html()
