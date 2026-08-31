import streamlit as st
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
