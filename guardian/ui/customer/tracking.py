import streamlit as st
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
