import streamlit as st
from ui.state import add_event
from ui.customer.home import process_checkout

def render():
    st.title("🧪 Golden Demo Orchestration")
    st.markdown("Use these controls to instantly initialize the exact deterministic states required for the hackathon presentation.")
    
    st.markdown("---")
    st.subheader("Golden Demo A — Delivery Protection (Customer Safelisting)")
    st.markdown("Demonstrates Guardian's ability to protect legitimate high-value customers from delivery anomalies.")
    if st.button("▶️ Run Demo A (Legitimate High-Value)"):
        process_checkout("ORD-82921", "C-00001", "P-PREMIUM", "Premium Smartphone", 79999)
        st.success("Demo A initialized. Switch to Customer Portal to view Order, or track delivery.")

    st.markdown("---")
    st.subheader("Golden Demo B — Fraud Investigation (Abuse Ring)")
    st.markdown("Demonstrates Guardian's 94% risk detection, network radar, and evidence gathering.")
    if st.button("▶️ Run Demo B (Suspicious Checkout)"):
        process_checkout("ORD-10001", "C-SUSP", "P-BUDGET", "Budget Smartphone", 24999)
        st.session_state.current_order = "ORD-10001"
        st.success("Demo B initialized. Switch to Analyst Investigation to see risk scoring and network graphs.")
        
    st.markdown("---")
    st.subheader("Golden Demo C — Dispute & AI Copilot")
    st.markdown("Demonstrates LLM Grounding, Dispute Generation, and Draft Response Approval.")
    if st.button("▶️ Run Demo C (Customer Dispute)"):
        # Setup Demo B first
        process_checkout("ORD-10002", "C-DISPUTE", "P-SMARTPHONE", "Smartphone", 39999)
        # Manually create dispute evidence
        if "unstructured_evidence" not in st.session_state:
            st.session_state.unstructured_evidence = {}
        st.session_state.unstructured_evidence["ORD-10002"] = [{
            "source_type": "CUSTOMER_DISPUTE",
            "author_type": "CUSTOMER",
            "timestamp": "2026-09-04T12:00:00",
            "content": "[ITEM_NOT_RECEIVED] I never received the package, but you marked it delivered. I want a refund now."
        }]
        st.session_state.current_order = "ORD-10002"
        add_event("📬 Customer submitted dispute for ORD-10002: ITEM_NOT_RECEIVED")
        st.success("Demo C initialized. Switch to Analyst Dispute Center.")
        
    st.markdown("---")
    st.subheader("System Reset")
    if st.button("🔄 Reset Demo State", type="primary"):
        st.session_state.orders = {}
        st.session_state.live_events = []
        st.session_state.cases = {}
        st.session_state.unstructured_evidence = {}
        st.success("Shared state reset cleanly. SQLite and Phase 3 models are intact.")
