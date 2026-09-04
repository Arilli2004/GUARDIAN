import streamlit as st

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
