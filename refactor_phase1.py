import os

folders = [
    "guardian/ui/customer",
    "guardian/ui/merchant",
    "guardian/ui/analyst"
]

for f in folders:
    os.makedirs(f, exist_ok=True)

files = {}

# We update state to have complete unified order objects and portal tracking
files["guardian/ui/state.py"] = """import streamlit as st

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
"""

# We update navigation to show portals
files["guardian/ui/navigation.py"] = """import streamlit as st

def sidebar_nav():
    with st.sidebar:
        st.markdown("<h2 style='text-align: center;'>GUARDIAN</h2>", unsafe_allow_html=True)
        
        # Global search
        search = st.text_input("🔍 Global Search...", placeholder="Order ID...")
        if search:
            if search in st.session_state.orders:
                st.session_state.current_order = search
                if st.session_state.current_portal == "customer":
                    st.session_state.active_page = "Tracking"
                elif st.session_state.current_portal == "merchant":
                    st.session_state.active_page = "Order Details"
                else:
                    st.session_state.active_page = "🔍 Order Investigation"
            else:
                st.error("Not found.")

        st.markdown("---")
        
        # Portal Switcher
        st.markdown("**CURRENT PORTAL**")
        portal = st.selectbox(
            "Switch Portal",
            options=["Customer", "Merchant", "Guardian Analyst"],
            index=["customer", "merchant", "analyst"].index(st.session_state.current_portal) if st.session_state.current_portal else 2
        )
        
        new_portal = {"Customer": "customer", "Merchant": "merchant", "Guardian Analyst": "analyst"}[portal]
        
        if new_portal != st.session_state.current_portal:
            st.session_state.current_portal = new_portal
            if new_portal == "customer":
                st.session_state.active_page = "Store Home"
            elif new_portal == "merchant":
                st.session_state.active_page = "Merchant Overview"
            else:
                st.session_state.active_page = "🏠 Command Center"
            st.rerun()

        st.markdown("---")

        if st.session_state.current_portal == "customer":
            pages = ["Store Home", "My Orders", "Tracking"]
        elif st.session_state.current_portal == "merchant":
            pages = ["Merchant Overview", "Order Management", "Order Details", "Delivery Operations", "Returns & Refunds", "Guardian Alerts"]
        else:
            pages = [
                "🏠 Command Center",
                "⚡ Live Transactions",
                "🔍 Order Investigation",
                "📦 Delivery Risk",
                "🕸️ Guardian Radar",
                "↩️ Returns",
                "🛡️ Chargebacks",
                "📄 Evidence Center",
                "📊 Model Performance",
                "⚙️ Policies",
                "🎬 Demo Mode"
            ]
            
        for p in pages:
            if st.button(p, use_container_width=True, type="primary" if st.session_state.active_page == p else "secondary"):
                st.session_state.active_page = p
                st.rerun()
                
        st.markdown("---")
        if st.button("Exit Portals"):
            st.session_state.current_portal = None
            st.rerun()
"""

# Application entry point
files["guardian/app.py"] = """import streamlit as st

st.set_page_config(page_title="GUARDIAN Ecosystem", layout="wide", page_icon="🛡️")

from ui.theme import apply_theme
from ui.state import init_state
from ui.navigation import sidebar_nav

# Analyst pages (existing)
import ui.pages.command_center as command_center
import ui.pages.live_transactions as live_transactions
import ui.pages.investigation as investigation
import ui.pages.delivery as delivery
import ui.pages.radar as radar
import ui.pages.returns as returns
import ui.pages.chargebacks as chargebacks
import ui.pages.evidence as evidence
import ui.pages.metrics as metrics
import ui.pages.policies as policies
import ui.pages.demo as demo

# Customer pages
import ui.customer.home as c_home
import ui.customer.orders as c_orders
import ui.customer.tracking as c_tracking

# Merchant pages
import ui.merchant.overview as m_overview
import ui.merchant.orders as m_orders
import ui.merchant.order_details as m_order_details
import ui.merchant.delivery as m_delivery

apply_theme()
init_state()

def render_portal_selector():
    st.markdown("<h1 style='text-align: center; margin-top: 50px;'>🛡️ GUARDIAN</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #888;'>AI TRANSACTION RISK MANAGER</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Protect every transaction lifecycle.</p>", unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.markdown("<div style='background: #1E1E1E; padding: 30px; border-radius: 12px; text-align: center; border: 1px solid #333;'>", unsafe_allow_html=True)
        st.markdown("<h2>👤 CUSTOMER</h2>", unsafe_allow_html=True)
        st.markdown("<p>Shop & Track</p><br>", unsafe_allow_html=True)
        if st.button("ENTER CUSTOMER PORTAL", use_container_width=True):
            st.session_state.current_portal = "customer"
            st.session_state.active_page = "Store Home"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown("<div style='background: #1E1E1E; padding: 30px; border-radius: 12px; text-align: center; border: 1px solid #333;'>", unsafe_allow_html=True)
        st.markdown("<h2>🏪 MERCHANT</h2>", unsafe_allow_html=True)
        st.markdown("<p>Manage Orders & Operations</p><br>", unsafe_allow_html=True)
        if st.button("ENTER MERCHANT PORTAL", use_container_width=True):
            st.session_state.current_portal = "merchant"
            st.session_state.active_page = "Merchant Overview"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with c3:
        st.markdown("<div style='background: #1E1E1E; padding: 30px; border-radius: 12px; text-align: center; border: 1px solid #333;'>", unsafe_allow_html=True)
        st.markdown("<h2>🧠 GUARDIAN</h2>", unsafe_allow_html=True)
        st.markdown("<p>Detect & Investigate</p><br>", unsafe_allow_html=True)
        if st.button("ENTER ANALYST PORTAL", use_container_width=True):
            st.session_state.current_portal = "analyst"
            st.session_state.active_page = "🏠 Command Center"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.current_portal is None:
    render_portal_selector()
else:
    sidebar_nav()
    page = st.session_state.active_page
    
    # Routing
    if st.session_state.current_portal == "customer":
        if page == "Store Home": c_home.render()
        elif page == "My Orders": c_orders.render()
        elif page == "Tracking": c_tracking.render()
        else: c_home.render()
        
    elif st.session_state.current_portal == "merchant":
        if page == "Merchant Overview": m_overview.render()
        elif page == "Order Management": m_orders.render()
        elif page == "Order Details": m_order_details.render()
        elif page == "Delivery Operations": m_delivery.render()
        else: m_overview.render()
        
    else: # Analyst
        if page == "🏠 Command Center": command_center.render()
        elif page == "⚡ Live Transactions": live_transactions.render()
        elif page == "🔍 Order Investigation": investigation.render()
        elif page == "📦 Delivery Risk": delivery.render()
        elif page == "🕸️ Guardian Radar": radar.render()
        elif page == "↩️ Returns": returns.render()
        elif page == "🛡️ Chargebacks": chargebacks.render()
        elif page == "📄 Evidence Center": evidence.render()
        elif page == "📊 Model Performance": metrics.render()
        elif page == "⚙️ Policies": policies.render()
        elif page == "🎬 Demo Mode": demo.render()
        else: command_center.render()
"""

# CUSTOMER PORTAL
files["guardian/ui/customer/home.py"] = """import streamlit as st
import random
from ui.state import trigger_event, add_event

def render():
    st.markdown("<div style='background: #fff; padding: 20px; border-radius: 8px; color: #000;'>", unsafe_allow_html=True)
    st.markdown("<h1>NOVA STORE</h1><p>Modern E-Commerce Experience</p>", unsafe_allow_html=True)
    st.markdown("</div><br>", unsafe_allow_html=True)
    
    st.header("Featured Products")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Premium Smartphone")
        st.markdown("₹79,999")
        st.markdown("⭐ 4.8 / 5.0")
        if st.button("BUY NOW - NORMAL (₹79,999)", key="buy_1"):
            order_id = f"ORD-{random.randint(90000, 99999)}"
            st.session_state.orders[order_id] = {
                "order_id": order_id, "customer_id": "C-NEW", "merchant_id": "M-NOVA",
                "product_id": "P-SMARTPHONE", "product_name": "Premium Smartphone",
                "amount": 79999, "order_status": "APPROVED", "payment_status": "PAID",
                "shipment_status": "PENDING", "delivery_status": "N/A", "delivery_attempts": 0,
                "return_status": "NONE", "refund_status": "NONE", "chargeback_status": "NONE",
                "guardian_decision": "APPROVE", "risk_status": "LOW", "risk": 15,
                "timeline": ["ORDER_CREATED", "PAYMENT_CONFIRMED"]
            }
            st.session_state.current_order = order_id
            add_event(f"⚡ New transaction received: {order_id} (₹79,999)")
            st.success(f"✓ Order Confirmed! Order ID: {order_id}")
            
    with c2:
        st.markdown("### Budget Smartphone")
        st.markdown("₹24,999")
        st.markdown("⭐ 4.2 / 5.0")
        if st.button("BUY NOW - SUSPICIOUS (₹24,999)", key="buy_2"):
            order_id = f"ORD-{random.randint(90000, 99999)}"
            st.session_state.orders[order_id] = {
                "order_id": order_id, "customer_id": "C-SUSP", "merchant_id": "M-NOVA",
                "product_id": "P-BUDGET", "product_name": "Budget Smartphone",
                "amount": 24999, "order_status": "PROCESSING", "payment_status": "PAID",
                "shipment_status": "PENDING", "delivery_status": "N/A", "delivery_attempts": 0,
                "return_status": "NONE", "refund_status": "NONE", "chargeback_status": "NONE",
                "guardian_decision": "MANUAL REVIEW", "risk_status": "HIGH", "risk": 94,
                "timeline": ["ORDER_CREATED", "PAYMENT_CONFIRMED"]
            }
            st.session_state.current_order = order_id
            add_event(f"⚡ New transaction received: {order_id}")
            add_event(f"🔴 Risk calculated: 94% for {order_id}")
            st.success(f"✓ Order Confirmed! Order ID: {order_id}")
"""

files["guardian/ui/customer/orders.py"] = """import streamlit as st

def render():
    st.title("My Orders")
    for oid, o in st.session_state.orders.items():
        st.markdown(f"### Order: {oid} - {o['product_name']} (₹{o['amount']})")
        st.markdown(f"**Status:** {o['order_status']} | **Delivery:** {o['delivery_status']}")
        if st.button(f"Track Order {oid}"):
            st.session_state.current_order = oid
            st.session_state.active_page = "Tracking"
            st.rerun()
        st.markdown("---")
"""

files["guardian/ui/customer/tracking.py"] = """import streamlit as st
from ui.state import trigger_event

def render():
    oid = st.session_state.current_order
    o = st.session_state.orders.get(oid)
    if not o:
        st.error("Order not found.")
        return
        
    st.markdown(f"<div style='background: #fff; padding: 20px; border-radius: 8px; color: #000;'><h2>Order #{oid} Tracking</h2></div><br>", unsafe_allow_html=True)
    
    st.subheader("Status")
    
    if o["order_status"] == "REFUNDED":
        st.success("💸 Refund Initiated.")
    
    if o["delivery_status"] == "ATTEMPT_FAILED":
        st.warning(f"⚠ Delivery attempt unsuccessful (Attempt {o['delivery_attempts']}). We'll try again.")
    elif o["delivery_status"] == "EXTENDED":
        st.info("🕒 Delivery window updated. We are still tracking your package.")
    elif o["delivery_status"] == "IN_TRANSIT":
        st.info("🚚 Package is In Transit.")
        
    st.markdown("### Timeline")
    for event in o["timeline"]:
        st.markdown(f"✓ {event}")
        
    if st.button("Request Return"):
        trigger_event(oid, "RETURN_REQUESTED")
        st.success("Return requested.")
"""

# MERCHANT PORTAL
files["guardian/ui/merchant/overview.py"] = """import streamlit as st

def render():
    st.title("NOVA COMMERCE - Merchant Operations")
    st.markdown("● Connected to Guardian")
    
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Today's Orders", len(st.session_state.orders))
    with c2: st.metric("Pending Shipments", sum(1 for o in st.session_state.orders.values() if o['shipment_status'] == 'PENDING'))
    with c3: st.metric("Guardian Alerts", sum(1 for o in st.session_state.orders.values() if o['risk_status'] == 'HIGH'))
"""

files["guardian/ui/merchant/orders.py"] = """import streamlit as st

def render():
    st.title("Order Management")
    
    for oid, o in st.session_state.orders.items():
        c1, c2, c3, c4 = st.columns(4)
        c1.write(f"**{oid}**")
        c2.write(f"₹{o['amount']}")
        
        if o['risk_status'] == 'HIGH':
            c3.error(f"🔴 Guardian: {o['guardian_decision']}")
        else:
            c3.success(f"🟢 Guardian: {o['guardian_decision']}")
            
        if c4.button(f"Manage", key=oid):
            st.session_state.current_order = oid
            st.session_state.active_page = "Order Details"
            st.rerun()
        st.markdown("---")
"""

files["guardian/ui/merchant/order_details.py"] = """import streamlit as st
from ui.state import trigger_event

def render():
    oid = st.session_state.current_order
    o = st.session_state.orders.get(oid)
    if not o:
        st.error("Order not found.")
        return
        
    st.title(f"Order Details: {oid}")
    st.write(f"**Product:** {o['product_name']} | **Amount:** ₹{o['amount']}")
    
    st.markdown("### Guardian Recommendation")
    if o['risk_status'] == 'HIGH':
        st.error(f"Risk: {o['risk']}% - {o['guardian_decision']}")
        if st.button("REVIEW IN GUARDIAN"):
            st.session_state.current_portal = "analyst"
            st.session_state.active_page = "🔍 Order Investigation"
            st.rerun()
    else:
        st.success(f"Risk: {o['risk']}% - {o['guardian_decision']}")
        
    st.markdown("### Actions")
    if o['shipment_status'] == "PENDING":
        if st.button("SHIP ORDER", type="primary"):
            trigger_event(oid, "SHIPMENT_CREATED")
            st.rerun()
            
    if o['shipment_status'] == "SHIPPED":
        st.info("Package is Shipped.")
"""

files["guardian/ui/merchant/delivery.py"] = """import streamlit as st
from ui.state import trigger_event

def render():
    st.title("Delivery Operations")
    
    for oid, o in st.session_state.orders.items():
        if o['shipment_status'] == "SHIPPED" and o['order_status'] != "REFUNDED":
            st.markdown(f"### {oid}")
            st.write(f"Attempts: {o['delivery_attempts']} | Status: {o['delivery_status']}")
            
            st.write(f"**Guardian Recommendation:** {o['guardian_decision']}")
            
            c1, c2, c3 = st.columns(3)
            if c1.button("FAIL DELIVERY", key=f"fail_{oid}"):
                trigger_event(oid, "DELIVERY_FAILED")
                st.rerun()
                
            if o['guardian_decision'] == "EXTEND 48 HOURS":
                if c2.button("EXTEND", key=f"ext_{oid}"):
                    trigger_event(oid, "DELIVERY_EXTENDED")
                    st.rerun()
                    
            if o['guardian_decision'] == "REFUND RECOMMENDED":
                if c3.button("APPROVE REFUND", type="primary", key=f"ref_{oid}"):
                    trigger_event(oid, "REFUND_APPROVED")
                    st.rerun()
            st.markdown("---")
"""

# Now we also need to update Analyst's Investigation to reflect the new `o` struct.
files["guardian/ui/pages/investigation.py"] = """import streamlit as st
from ui.components import kpi_card, format_currency

def render():
    order_id = st.session_state.current_order
    order = st.session_state.orders.get(order_id, {})
    
    if not order:
        st.error(f"Order {order_id} not found.")
        return
        
    st.markdown(f"<h1>ORDER {order_id}</h1>", unsafe_allow_html=True)
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi_card("Amount", format_currency(order.get('amount', 0)))
    with c2: 
        risk = order.get('risk', 0)
        c = "color-critical" if risk > 80 else "color-low"
        kpi_card("Risk Score", f"{risk}%", c)
    with c3: kpi_card("Status", order.get('order_status', 'Unknown'))
    with c4: kpi_card("Customer", order.get('customer_id', 'Unknown'))
    
    st.markdown("---")
    
    t1, t2, t3, t4, t5, t6 = st.tabs(["Risk Summary", "Order Timeline", "Delivery", "Network", "Returns/Chargebacks", "Evidence"])
    
    with t1:
        st.subheader("Why Guardian Flagged This Order")
        if order.get('risk', 0) > 80:
            st.progress(0.94)
            st.markdown(\"""
            * **31%** Return frequency
            * **24%** Shared device (DEV-27 matched 6 accounts)
            * **18%** Shared address
            * **14%** Previous chargebacks
            * **8%** High-value item
            \""")
            st.error(f"**RECOMMENDED ACTION: {order.get('guardian_decision', 'REVIEW')}**")
            if st.button("INVESTIGATE IN RADAR"):
                st.session_state.active_page = "🕸️ Guardian Radar"
                st.rerun()
        else:
            st.progress(0.12)
            st.success("Low Risk. Normal customer behavior.")
            
    with t2:
        st.subheader("Lifecycle Timeline")
        for ev in order.get("timeline", []):
            st.markdown(f"- [x] **{ev}**")
        
    with t3:
        st.subheader("Delivery Status")
        st.markdown(f"**Current State:** {order.get('delivery_status', 'Unknown')}")
        st.markdown(f"**Attempts:** {order.get('delivery_attempts', 0)}")
        
    with t4:
        st.subheader("Device / Address / Payment Connections")
        st.markdown("Device **DEV-27** is connected to 6 other accounts. High risk of coordinated activity.")
        
    with t5:
        st.subheader("Returns & Chargebacks")
        st.markdown(f"Return Status: {order.get('return_status', 'NONE')}")
        st.markdown(f"Chargeback Status: {order.get('chargeback_status', 'NONE')}")
        
    with t6:
        st.subheader("Evidence")
        st.markdown("Evidence gathering not required at this stage unless charged back.")
"""

import sys
for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
print("Files created.")
