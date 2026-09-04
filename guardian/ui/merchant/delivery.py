import streamlit as st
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
