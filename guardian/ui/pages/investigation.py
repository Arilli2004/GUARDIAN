import streamlit as st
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
            st.markdown("""
            * **31%** Return frequency
            * **24%** Shared device (DEV-27 matched 6 accounts)
            * **18%** Shared address
            * **14%** Previous chargebacks
            * **8%** High-value item
            """)
            st.error("**RECOMMENDED ACTION: MANUAL REVIEW**")
            if st.button("INVESTIGATE IN RADAR"):
                st.session_state.active_page = "🕸️ Guardian Radar"
                st.rerun()
        else:
            st.progress(0.12)
            st.success("Low Risk. Normal customer behavior.")
            
    with t2:
        st.subheader("Lifecycle Timeline")
        st.markdown("""
        - [x] **Order Created** 
        - [x] **Payment Confirmed** 
        - [x] **Risk Analysis**
        - [ ] **Shipment Created**
        """)
        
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
