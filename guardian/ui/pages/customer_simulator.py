import streamlit as st
from ui.components import add_event

def render():
    st.title("NOVA STORE")
    st.markdown("Customer Simulation Interface")
    st.markdown("---")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("""
        <div style="background:#fff; padding:20px; border-radius:10px; color:#000; text-align:center;">
            <h3>Product Image</h3>
        </div>
        """, unsafe_allow_html=True)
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
