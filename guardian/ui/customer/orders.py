import streamlit as st
import datetime

def render():
    st.title("My Orders")
    
    if "unstructured_evidence" not in st.session_state:
        st.session_state.unstructured_evidence = {}
        
    for oid, o in st.session_state.orders.items():
        st.markdown(f"### Order: {oid} - {o['product_name']} (₹{o['amount']})")
        st.markdown(f"**Status:** {o['order_status']} | **Delivery:** {o['delivery_status']}")
        
        c1, c2 = st.columns([1, 4])
        with c1:
            if st.button(f"Track Order", key=f"track_{oid}"):
                st.session_state.current_order = oid
                st.session_state.active_page = "Tracking"
                st.rerun()
                
        with st.expander("Report Issue / Dispute"):
            issue_type = st.selectbox("Issue Type", ["ITEM_NOT_RECEIVED", "WRONG_ITEM", "DAMAGED_ITEM", "OTHER"], key=f"type_{oid}")
            message = st.text_area("Describe the issue", key=f"msg_{oid}")
            if st.button("Submit Dispute", key=f"submit_{oid}"):
                if oid not in st.session_state.unstructured_evidence:
                    st.session_state.unstructured_evidence[oid] = []
                    
                evidence = {
                    "source_type": "CUSTOMER_DISPUTE",
                    "author_type": "CUSTOMER",
                    "timestamp": datetime.datetime.now().isoformat(),
                    "content": f"[{issue_type}] {message}"
                }
                
                st.session_state.unstructured_evidence[oid].append(evidence)
                
                from ui.state import add_event
                add_event(f"📬 Customer submitted dispute for {oid}: {issue_type}")
                st.success("Dispute submitted successfully. Our team will review your case.")
                
        # Show Resolution if Merchant has sent one
        if o.get('guardian_decision') in ["REFUND APPROVED", "REPLACEMENT APPROVED"]:
            st.success(f"**Resolution:** {o['guardian_decision']}")
            
        st.markdown("---")
