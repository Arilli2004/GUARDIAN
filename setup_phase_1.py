import os

folders = [
    "guardian/data",
    "guardian/models",
    "guardian/database",
    "guardian/engine",
    "guardian/graph",
    "guardian/evidence",
    "guardian/simulation",
    "guardian/ui",
    "guardian/ui/pages"
]

for f in folders:
    os.makedirs(f, exist_ok=True)

files = {}

files["guardian/requirements.txt"] = """streamlit
pandas
plotly
pyvis
networkx
"""

files["guardian/README.md"] = """# GUARDIAN - Phase 1

This is the UI Foundation / Product Shell for Guardian.
Run with:
```
cd guardian
pip install -r requirements.txt
streamlit run app.py
```
"""

files["guardian/app.py"] = """import streamlit as st

st.set_page_config(page_title="GUARDIAN", layout="wide", page_icon="🛡️")

from ui.theme import apply_theme
from ui.state import init_state
from ui.navigation import sidebar_nav

import ui.pages.command_center as command_center
import ui.pages.customer_simulator as customer_simulator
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

apply_theme()
init_state()
sidebar_nav()

page = st.session_state.active_page

if page == "🏠 Command Center": command_center.render()
elif page == "🛒 Customer Simulator": customer_simulator.render()
elif page == "⚡ Live Transactions": live_transactions.render()
elif page == "🔍 Order Investigation": investigation.render()
elif page == "📦 Delivery": delivery.render()
elif page == "🕸️ Guardian Radar": radar.render()
elif page == "↩️ Returns": returns.render()
elif page == "🛡️ Chargebacks": chargebacks.render()
elif page == "📄 Evidence Center": evidence.render()
elif page == "📊 Model Performance": metrics.render()
elif page == "⚙️ Policies": policies.render()
elif page == "🎬 Demo Mode": demo.render()
else: command_center.render()
"""

# Theme
files["guardian/ui/theme.py"] = """import streamlit as st

def apply_theme():
    st.markdown(\"""
    <style>
    .stApp {
        background-color: #121212;
        color: #E0E0E0;
    }
    /* Main elements */
    h1, h2, h3, h4 {
        color: #FFFFFF !important;
        font-family: 'Inter', sans-serif;
    }
    /* KPI Cards */
    .kpi-card {
        background-color: #1E1E1E;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #333;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .kpi-title {
        font-size: 13px;
        color: #A0A0A0;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 32px;
        font-weight: 700;
        color: #FFFFFF;
    }
    /* Colors */
    .color-low { color: #10B981 !important; }
    .color-medium { color: #F59E0B !important; }
    .color-high { color: #F97316 !important; }
    .color-critical { color: #EF4444 !important; }
    .color-info { color: #3B82F6 !important; }
    
    /* Badges */
    .badge {
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-low { background: rgba(16, 185, 129, 0.15); color: #10B981; border: 1px solid rgba(16, 185, 129, 0.3); }
    .badge-medium { background: rgba(245, 158, 11, 0.15); color: #F59E0B; border: 1px solid rgba(245, 158, 11, 0.3); }
    .badge-high { background: rgba(249, 115, 22, 0.15); color: #F97316; border: 1px solid rgba(249, 115, 22, 0.3); }
    .badge-critical { background: rgba(239, 68, 68, 0.15); color: #EF4444; border: 1px solid rgba(239, 68, 68, 0.3); }
    .badge-info { background: rgba(59, 130, 246, 0.15); color: #3B82F6; border: 1px solid rgba(59, 130, 246, 0.3); }
    
    /* Live Feed */
    .feed-event {
        padding: 8px 0;
        border-bottom: 1px solid #2A2A2A;
        font-size: 14px;
    }
    .feed-time {
        color: #888;
        font-family: monospace;
        margin-right: 10px;
    }
    
    /* Tables */
    .stTable {
        background-color: #1E1E1E;
        border-radius: 8px;
    }
    th {
        background-color: #252525 !important;
        color: #A0A0A0 !important;
    }
    td {
        color: #E0E0E0 !important;
    }
    </style>
    \""", unsafe_allow_html=True)
"""

# State
files["guardian/ui/state.py"] = """import streamlit as st

def init_state():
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
        st.session_state.orders = {
            "ORD-82921": {"customer": "C-18291", "amount": 24999, "risk": 94, "delivery": "Delayed", "return": "-", "status": "MANUAL REVIEW", "action": "Review"},
            "ORD-10001": {"customer": "C-10001", "amount": 2499, "risk": 12, "delivery": "On Track", "return": "-", "status": "APPROVED", "action": "None"},
            "ORD-30021": {"customer": "C-30021", "amount": 79999, "risk": 20, "delivery": "Delayed", "return": "-", "status": "APPROVED", "action": "Extend 48h"},
            "ORD-40021": {"customer": "C-40021", "amount": 79999, "risk": 15, "delivery": "Failed", "return": "-", "status": "APPROVED", "action": "Refund"}
        }
"""

# Components
files["guardian/ui/components.py"] = """import streamlit as st
import datetime

def format_currency(val):
    return f"₹{val:,.0f}"

def kpi_card(title, value, color_class=""):
    st.markdown(f\"""
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value {color_class}">{value}</div>
    </div>
    \""", unsafe_allow_html=True)

def badge(text, level="info"):
    st.markdown(f'<span class="badge badge-{level}">{text}</span>', unsafe_allow_html=True)

def add_event(msg):
    now = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state.live_events.insert(0, {"time": now, "msg": msg})

def render_feed():
    st.subheader("Guardian Live Feed")
    for ev in st.session_state.live_events[:15]:
        st.markdown(f'<div class="feed-event"><span class="feed-time">{ev["time"]}</span>{ev["msg"]}</div>', unsafe_allow_html=True)
"""

# Navigation
files["guardian/ui/navigation.py"] = """import streamlit as st

def sidebar_nav():
    with st.sidebar:
        st.markdown("<h2 style='text-align: center;'>GUARDIAN</h2>", unsafe_allow_html=True)
        st.markdown("<div style='text-align: center; color: #10B981; font-weight: bold; margin-bottom: 20px;'>● SYSTEM LIVE</div>", unsafe_allow_html=True)
        
        search = st.text_input("🔍 Search Guardian...", placeholder="Order ID, Customer ID...")
        if search:
            st.session_state.current_order = search
            st.session_state.active_page = "🔍 Order Investigation"
            
        st.markdown("---")
        
        pages = [
            "🏠 Command Center",
            "🛒 Customer Simulator",
            "⚡ Live Transactions",
            "🔍 Order Investigation",
            "📦 Delivery",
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
"""

# Page: command_center
files["guardian/ui/pages/command_center.py"] = """import streamlit as st
from ui.components import kpi_card, format_currency, render_feed

def render():
    st.title("Command Center")
    st.markdown("Macro view of system health and active risks.")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi_card("Protected ₹", format_currency(st.session_state.protected_money), "color-low")
    with c2: kpi_card("High-Risk Transactions", "14", "color-critical")
    with c3: kpi_card("Active Orders", "1,245")
    with c4: kpi_card("Delivery Issues", "8", "color-medium")
    
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader("Recent High-Risk Transactions")
        st.table([
            {"Order": "ORD-82921", "Customer": "C-18291", "Amount": "₹24,999", "Risk": "94%", "Status": "MANUAL REVIEW"},
            {"Order": "ORD-81102", "Customer": "C-11002", "Amount": "₹12,499", "Risk": "88%", "Status": "HOLD"},
            {"Order": "ORD-79921", "Customer": "C-09921", "Amount": "₹4,999", "Risk": "72%", "Status": "VERIFY"}
        ])
    with col2:
        render_feed()
"""

# Page: live_transactions
files["guardian/ui/pages/live_transactions.py"] = """import streamlit as st

def render():
    st.title("Live Transactions")
    st.markdown("Real-time view of all incoming transactions.")
    
    col1, col2, col3 = st.columns(3)
    with col1: st.text_input("Filter by Order ID")
    with col2: st.selectbox("Filter by Risk", ["All", "Critical", "High", "Medium", "Low"])
    with col3: st.selectbox("Filter by Status", ["All", "Approved", "Manual Review", "Hold"])
    
    st.table([
        {"Order": "ORD-82921", "Customer": "C-18291", "Amount": "₹24,999", "Risk": "94%", "Delivery": "Delayed", "Return": "-", "Status": "MANUAL REVIEW", "Action": "Review"},
        {"Order": "ORD-10001", "Customer": "C-10001", "Amount": "₹2,499", "Risk": "12%", "Delivery": "On Track", "Return": "-", "Status": "APPROVED", "Action": "None"},
        {"Order": "ORD-30021", "Customer": "C-30021", "Amount": "₹79,999", "Risk": "20%", "Delivery": "Delayed", "Return": "-", "Status": "APPROVED", "Action": "Extend 48h"},
        {"Order": "ORD-40021", "Customer": "C-40021", "Amount": "₹79,999", "Risk": "15%", "Delivery": "Failed", "Return": "-", "Status": "APPROVED", "Action": "Refund"}
    ])
"""

# Page: investigation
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
    with c3: kpi_card("Status", order.get('status', 'Unknown'))
    with c4: kpi_card("Customer", order.get('customer', 'Unknown'))
    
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
            st.error("**RECOMMENDED ACTION: MANUAL REVIEW**")
            if st.button("INVESTIGATE IN RADAR"):
                st.session_state.active_page = "🕸️ Guardian Radar"
                st.rerun()
        else:
            st.progress(0.12)
            st.success("Low Risk. Normal customer behavior.")
            
    with t2:
        st.subheader("Lifecycle Timeline")
        st.markdown(\"""
        - [x] **Order Created** 
        - [x] **Payment Confirmed** 
        - [x] **Risk Analysis**
        - [ ] **Shipment Created**
        \""")
        
    with t3:
        st.subheader("Delivery Status")
        st.markdown(f"**Current State:** {order.get('delivery', 'Unknown')}")
        
    with t4:
        st.subheader("Device / Address / Payment Connections")
        st.markdown("Device **DEV-27** is connected to 6 other accounts. High risk of coordinated activity.")
        
    with t5:
        st.subheader("Returns & Chargebacks")
        st.markdown("No active returns or chargebacks.")
        
    with t6:
        st.subheader("Evidence")
        st.markdown("Evidence gathering not required at this stage.")
"""

# Page: delivery
files["guardian/ui/pages/delivery.py"] = """import streamlit as st

def render():
    st.title("Delivery Monitor")
    
    st.subheader("Active Delivery Issues")
    
    st.markdown("### Attempt 2 Failed: Package Still Moving")
    st.info("DELIVERY DELAY DETECTED - Attempt 2 / 3")
    st.markdown("**Guardian recommendation:** 🟡 EXTEND DELIVERY WINDOW (48 HOURS)")
    if st.button("Extend 48 Hours"):
        st.success("Extended delivery window by 48 hours.")
        
    st.markdown("---")
    st.markdown("### Attempt 3 Failed: Delivery Window Exceeded")
    st.error("DELIVERY FAILURE - Attempts 3 / 3")
    st.markdown("**Guardian recommendation:** 🔴 REFUND")
    if st.button("Approve Refund (₹79,999)"):
        st.success("Refund approved.")
        
    st.markdown("---")
    st.subheader("Delivery Timeline Example")
    st.markdown(\"""
    - [x] ORDER
    - [x] PAYMENT
    - [x] SHIPPED
    - [x] IN TRANSIT
    - [ ] OUT FOR DELIVERY
    - [ ] DELIVERED
    \""")
"""

# Page: radar
files["guardian/ui/pages/radar.py"] = """import streamlit as st

def render():
    st.title("Guardian Radar")
    st.markdown("Network analysis and abuse rings visualization.")
    
    c1, c2 = st.columns([3, 1])
    with c1:
        st.markdown("*Graph visualization placeholder*")
        st.markdown(\"""
        ```text
                         DEV-27
                        /  |  \\
                       /   |   \\
                     C1    C2    C3
                      \\    |    /
                       \\   |   /
                        ADDR-09
        ```
        \""")
    with c2:
        st.subheader("Network Risk")
        st.error("91%")
        st.markdown(\"""
        - **Connected Accounts:** 7
        - **Shared Devices:** 2
        - **Shared Addresses:** 3
        - **Returns:** 11
        - **Potential Exposure:** ₹98,400
        \""")
"""

# Page: returns
files["guardian/ui/pages/returns.py"] = """import streamlit as st

def render():
    st.title("Return Requests")
    st.table([
        {"Return ID": "RET-101", "Order": "ORD-82921", "Amount": "₹24,999", "Risk": "82%", "Status": "REVIEW", "Action": "Verify"},
        {"Return ID": "RET-102", "Order": "ORD-10001", "Amount": "₹2,499", "Risk": "5%", "Status": "AUTO-ACCEPT", "Action": "None"}
    ])
"""

# Page: chargebacks
files["guardian/ui/pages/chargebacks.py"] = """import streamlit as st

def render():
    st.title("Open Chargebacks")
    st.table([
        {"Case": "CB-18291", "Order": "ORD-82921", "Amount": "₹79,999", "Reason Code": "13.1", "Evidence": "80%", "Status": "OPEN"}
    ])
"""

# Page: evidence
files["guardian/ui/pages/evidence.py"] = """import streamlit as st
import time
from ui.components import add_event

def render():
    st.title("Evidence Center")
    
    st.subheader("CHARGEBACK CASE CB-18291")
    st.markdown("**Order:** ORD-82921 | **Amount:** ₹79,999 | **Reason Code:** 13.1 (Merchandise Not Received)")
    
    st.markdown("### EVIDENCE COMPLETENESS: 80%")
    st.markdown(\"""
    - [x] Tracking ID
    - [x] Delivery confirmation
    - [x] Order details
    - [ ] ⚠ **EVIDENCE GAP**: Delivery timestamp
    \""")
    
    if st.button("GENERATE EVIDENCE PACK", type="primary"):
        with st.status("Building Grounded Narrative...", expanded=True) as status:
            st.write("Retrieving transaction evidence... ✓")
            time.sleep(0.5)
            st.write("Checking reason code... ✓")
            time.sleep(0.5)
            st.write("Checking delivery... ✓")
            time.sleep(0.5)
            st.write("Checking customer history... ✓")
            time.sleep(0.5)
            st.write("Generating grounded narrative... ✓")
            time.sleep(0.5)
            st.write("Building PDF... ✓")
            status.update(label="Evidence Packet Ready", state="complete", expanded=False)
        st.success("PDF Generated.")
        add_event("✓ Evidence packet generated for CB-18291")
"""

# Page: metrics
files["guardian/ui/pages/metrics.py"] = """import streamlit as st
from ui.components import kpi_card

def render():
    st.title("Model Performance")
    st.markdown("Evaluated on Held-out Test Set")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi_card("Precision", "94.2%")
    with c2: kpi_card("Recall", "88.7%")
    with c3: kpi_card("F1 Score", "91.3%")
    with c4: kpi_card("False Positive Rate", "1.2%")
    
    st.markdown("---")
    st.subheader("Business Impact")
    col1, col2, col3 = st.columns(3)
    with col1: kpi_card("Missed Fraud Cost", "₹1,24,000", "color-high")
    with col2: kpi_card("False Positive Cost", "₹12,000", "color-low")
    with col3: kpi_card("Net Impact", "+₹11,48,500", "color-low")
"""

# Page: policies
files["guardian/ui/pages/policies.py"] = """import streamlit as st

def render():
    st.title("Merchant Policies")
    
    st.subheader("Delivery Protection")
    st.number_input("Maximum failed attempts", value=3)
    st.number_input("Maximum extension (hours)", value=48)
    st.checkbox("Auto-refund enabled", value=True)
    
    st.subheader("Risk Engine")
    st.slider("High-risk threshold (%)", min_value=0, max_value=100, value=70)
    st.slider("Critical threshold (%)", min_value=0, max_value=100, value=90)
    st.number_input("Require manual review above (₹)", value=50000)
"""

# Page: demo
files["guardian/ui/pages/demo.py"] = """import streamlit as st
from ui.components import add_event

def render():
    st.title("Demo Mode Simulator")
    
    st.subheader("Customer")
    c1, c2 = st.columns(2)
    with c1: 
        if st.button("Normal Order (₹2,499)"):
            add_event("⚡ New transaction received: ORD-10001 (₹2,499)")
            add_event("✓ Risk calculated: 12% (Approved)")
            st.success("Normal order injected.")
    with c2:
        if st.button("Suspicious Order (₹24,999)"):
            add_event("⚡ New transaction received: ORD-82921 (₹24,999)")
            add_event("⚠ Device matched 6 accounts")
            add_event("🔴 Risk calculated: 94% (Manual Review)")
            st.session_state.current_order = "ORD-82921"
            st.success("Suspicious order injected.")
            
    st.subheader("Delivery")
    cols = st.columns(6)
    with cols[0]: st.button("Ship Order")
    with cols[1]: st.button("Failed #1")
    with cols[2]: st.button("Failed #2")
    with cols[3]: st.button("Extend")
    with cols[4]: st.button("Failed #3")
    with cols[5]: st.button("Delivered")
    
    st.subheader("Return & Chargeback")
    if st.button("Create Chargeback (CB-18291)"):
        add_event("🚨 Chargeback CB-18291 created for ORD-82921")
        st.success("Chargeback triggered.")
"""

# Page: customer_simulator
files["guardian/ui/pages/customer_simulator.py"] = """import streamlit as st
from ui.components import add_event

def render():
    st.title("NOVA STORE")
    st.markdown("Customer Simulation Interface")
    st.markdown("---")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(\"""
        <div style="background:#fff; padding:20px; border-radius:10px; color:#000; text-align:center;">
            <h3>Product Image</h3>
        </div>
        \""", unsafe_allow_html=True)
    with col2:
        st.header("Premium Smartphone")
        st.subheader("₹79,999")
        st.markdown("**Features:** 256GB Storage, 12GB RAM, 5G")
        
        if st.button("BUY NOW", type="primary"):
            st.success("✓ Order Created: ORD-82921")
            st.info("Guardian is verifying your order...")
            add_event("⚡ New transaction received: ORD-82921 (₹79,999)")
            add_event("✓ Customer history analyzed")
            add_event("🔴 Risk calculated: 94%")
"""

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Phase 1 setup complete.")
