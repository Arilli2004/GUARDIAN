import streamlit as st
import time
from ui.components import add_event

def render():
    st.title("Evidence Center")
    
    st.subheader("CHARGEBACK CASE CB-18291")
    st.markdown("**Order:** ORD-82921 | **Amount:** ₹79,999 | **Reason Code:** 13.1 (Merchandise Not Received)")
    
    st.markdown("### EVIDENCE COMPLETENESS: 80%")
    st.markdown("""
    - [x] Tracking ID
    - [x] Delivery confirmation
    - [x] Order details
    - [ ] ⚠ **EVIDENCE GAP**: Delivery timestamp
    """)
    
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
