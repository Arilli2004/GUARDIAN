import streamlit as st

def init_state():
    if "current_portal" not in st.session_state:
        st.session_state.current_portal = None
        
    if "active_page" not in st.session_state:
        st.session_state.active_page = "🏠 Command Center"
        
    if "protected_money" not in st.session_state:
        st.session_state.protected_money = 1284500
        
    if "exposure" not in st.session_state:
        st.session_state.exposure = 98400
        
    if "live_events" not in st.session_state:
        st.session_state.live_events = [
            {"time": "09:15:01", "msg": "⚡ System Initialized"},
        ]
        
    if "current_order" not in st.session_state:
        st.session_state.current_order = "ORD-82921"
    
    if "orders" not in st.session_state:
        # Unified order structure for all portals
        st.session_state.orders = {
            "ORD-82921": {
                "order_id": "ORD-82921",
                "customer_id": "C-18291",
                "merchant_id": "M-NOVA",
                "product_id": "P-SMARTPHONE",
                "product_name": "Premium Smartphone",
                "amount": 24999,
                "order_status": "PROCESSING",
                "payment_status": "PAID",
                "shipment_status": "PENDING",
                "delivery_status": "N/A",
                "delivery_attempts": 0,
                "return_status": "NONE",
                "refund_status": "NONE",
                "chargeback_status": "NONE",
                "guardian_decision": "MANUAL REVIEW",
                "risk_status": "HIGH",
                "risk": 94,
                "timeline": ["ORDER_CREATED", "PAYMENT_CONFIRMED", "RISK_ANALYSIS_COMPLETED"]
            },
            "ORD-10001": {
                "order_id": "ORD-10001",
                "customer_id": "C-10001",
                "merchant_id": "M-NOVA",
                "product_id": "P-HEADPHONES",
                "product_name": "Wireless Headphones",
                "amount": 2499,
                "order_status": "APPROVED",
                "payment_status": "PAID",
                "shipment_status": "PENDING",
                "delivery_status": "N/A",
                "delivery_attempts": 0,
                "return_status": "NONE",
                "refund_status": "NONE",
                "chargeback_status": "NONE",
                "guardian_decision": "APPROVE",
                "risk_status": "LOW",
                "risk": 12,
                "timeline": ["ORDER_CREATED", "PAYMENT_CONFIRMED", "RISK_ANALYSIS_COMPLETED", "ORDER_APPROVED"]
            }
        }

def add_event(msg):
    import datetime
    now = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state.live_events.insert(0, {"time": now, "msg": msg})

def trigger_event(order_id, event_type, details=None):
    if order_id in st.session_state.orders:
        order = st.session_state.orders[order_id]
        if event_type not in order["timeline"]:
            order["timeline"].append(event_type)
        
        # State transitions
        if event_type == "SHIPMENT_CREATED":
            order["shipment_status"] = "SHIPPED"
            order["delivery_status"] = "IN_TRANSIT"
            add_event(f"📦 Shipment created for {order_id}")
            
        elif event_type == "DELIVERY_FAILED":
            order["delivery_attempts"] += 1
            order["delivery_status"] = "ATTEMPT_FAILED"
            add_event(f"⚠️ Delivery attempt {order['delivery_attempts']} failed for {order_id}")
            
            if order["delivery_attempts"] == 3:
                order["guardian_decision"] = "REFUND RECOMMENDED"
                add_event(f"🔴 {order_id} reached 3 failed attempts. Refund recommended.")
            elif order["delivery_attempts"] == 2:
                order["guardian_decision"] = "EXTEND 48 HOURS"
                add_event(f"🟡 Guardian recommends extending delivery for {order_id}")
            else:
                order["guardian_decision"] = "RETRY"
                
        elif event_type == "DELIVERY_EXTENDED":
            order["delivery_status"] = "EXTENDED"
            add_event(f"✅ Delivery window extended for {order_id}")
            
        elif event_type == "REFUND_APPROVED":
            order["refund_status"] = "PROCESSING"
            order["order_status"] = "REFUNDED"
            add_event(f"💸 Refund approved for {order_id}")
            
        elif event_type == "RETURN_REQUESTED":
            order["return_status"] = "REQUESTED"
            add_event(f"↩️ Return requested for {order_id}")
            
        elif event_type == "CHARGEBACK_CREATED":
            order["chargeback_status"] = "OPEN"
            add_event(f"🚨 Chargeback created for {order_id}")
