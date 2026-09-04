import streamlit as st

def render():
    st.title("NOVA COMMERCE - Merchant Operations")
    st.markdown("● Connected to Guardian")
    
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Today's Orders", len(st.session_state.orders))
    with c2: st.metric("Pending Shipments", sum(1 for o in st.session_state.orders.values() if o['shipment_status'] == 'PENDING'))
    with c3: st.metric("Guardian Alerts", sum(1 for o in st.session_state.orders.values() if o['risk_status'] == 'HIGH'))
