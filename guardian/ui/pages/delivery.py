import streamlit as st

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
    st.markdown("""
    - [x] ORDER
    - [x] PAYMENT
    - [x] SHIPPED
    - [x] IN TRANSIT
    - [ ] OUT FOR DELIVERY
    - [ ] DELIVERED
    """)
