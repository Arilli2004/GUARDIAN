import streamlit as st
from ui.state import add_event

def render():
    st.title("Dispute Center")
    st.markdown("Manage open disputes submitted by customers.")
    
    if "unstructured_evidence" not in st.session_state or not st.session_state.unstructured_evidence:
        st.info("No active disputes.")
        return
        
    for oid, evidences in st.session_state.unstructured_evidence.items():
        case = st.session_state.cases.get(oid, {})
        dispute_ev = [e for e in evidences if e['source_type'] == 'CUSTOMER_DISPUTE']
        
        if not dispute_ev:
            continue
            
        with st.expander(f"Dispute: {oid}", expanded=True):
            st.markdown(f"**Customer Claim:** {dispute_ev[-1]['content']}")
            st.markdown(f"**Submitted At:** {dispute_ev[-1]['timestamp']}")
            
            if case:
                st.markdown(f"**Guardian AI Assessment:** {case.get('recommendation', {}).get('action', 'N/A')}")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Open Investigation", key=f"inv_{oid}"):
                    st.session_state.current_order = oid
                    st.session_state.active_page = "🔍 Order Investigation"
                    st.rerun()
                    
            with col2:
                action = st.selectbox("Resolve Dispute", ["APPROVE REFUND", "REJECT DISPUTE", "REQUEST MORE INFO"], key=f"act_{oid}")
                if st.button("Apply Resolution", key=f"res_{oid}"):
                    order = st.session_state.orders.get(oid)
                    if order:
                        order['guardian_decision'] = action
                        add_event(f"⚖️ Dispute {oid} Resolved -> {action}")
                        st.success(f"Resolved as {action}")
