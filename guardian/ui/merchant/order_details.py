import streamlit as st
from ui.state import trigger_event, add_event

def render():
    oid = st.session_state.current_order
    o = st.session_state.orders.get(oid)
    if not o:
        st.error("Order not found.")
        return
        
    st.title(f"Order Details: {oid}")
    st.write(f"**Product:** {o['product_name']} | **Amount:** ₹{o['amount']}")
    
    st.markdown("### Guardian Assessment")
    if o.get('risk_status') == 'HIGH' or o.get('risk', 0) > 50:
        st.error(f"Risk: {o.get('risk', 0)}% - {o.get('guardian_decision', 'REVIEW')}")
    else:
        st.success(f"Risk: {o.get('risk', 0)}% - {o.get('guardian_decision', 'APPROVE')}")
        
    # Check for Disputes
    unstructured = st.session_state.get('unstructured_evidence', {}).get(oid, [])
    disputes = [u for u in unstructured if u['source_type'] == 'CUSTOMER_DISPUTE']
    
    if disputes:
        st.markdown("---")
        st.error("⚠️ Active Customer Dispute")
        st.write(f"**Customer Message:** {disputes[-1]['content']}")
        
        case = st.session_state.get('cases', {}).get(oid, {})
        if case and 'approved_draft' in case:
            st.success("An Analyst has prepared a response for this dispute.")
            st.markdown("**Prepared Response:**")
            st.info(case['approved_draft'])
            
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Send to Customer & Resolve"):
                    o['guardian_decision'] = "DISPUTE RESOLVED"
                    add_event(f"🏢 Merchant sent AI response to Customer for {oid}")
                    st.success("Response sent to customer.")
                    st.rerun()
            with c2:
                if st.button("Approve Refund instead"):
                    o['guardian_decision'] = "REFUND APPROVED"
                    add_event(f"🏢 Merchant approved refund for {oid}")
                    st.success("Refund processed.")
                    st.rerun()
        elif case and 'draft' in case:
            st.warning("Guardian is actively investigating this dispute. An AI draft is pending analyst approval.")
        else:
            st.info("Guardian has received the dispute and is compiling evidence.")

    st.markdown("---")
    st.markdown("### Fulfillment Actions")
    if o.get('shipment_status') == "PENDING":
        if st.button("SHIP ORDER", type="primary"):
            trigger_event(oid, "SHIPMENT_CREATED")
            st.rerun()
            
    if o.get('shipment_status') == "SHIPPED":
        st.info("Package is Shipped.")
