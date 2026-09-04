import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'guardian')))
from ui.state import init_state
import streamlit as st
from ui.customer.home import process_checkout

# Setup mock state for testing out of Streamlit container context
try:
    init_state()
except Exception as e:
    class MockSessionState(dict):
        def __getattr__(self, name): return self[name]
        def __setattr__(self, name, value): self[name] = value
    st.session_state = MockSessionState()
    st.session_state.orders = {}
    st.session_state.live_events = []
    st.success = lambda x: print("SUCCESS:", x)

    # Let's run it!
    print("Running Golden Demo Checkout Integration...")
    process_checkout("ORD-TEST1", "C-NEW", "P-SMARTPHONE", "Premium Smartphone", 79999)
    print("Order Created:", st.session_state.orders["ORD-TEST1"]["guardian_decision"])
    
    process_checkout("ORD-TEST2", "C-SUSP", "P-BUDGET", "Budget Smartphone", 24999)
    print("Suspicious Order Created:", st.session_state.orders["ORD-TEST2"]["guardian_decision"])

    print("Simulating Customer Dispute...")
    # Add unstructured evidence manually to simulate ui/customer/orders.py action
    st.session_state.unstructured_evidence = {}
    st.session_state.unstructured_evidence["ORD-TEST2"] = [{
        "source_type": "CUSTOMER_DISPUTE",
        "author_type": "CUSTOMER",
        "timestamp": "2026-09-04T12:00:00",
        "content": "[ITEM_NOT_RECEIVED] I never got my phone!"
    }]
    
    print("Initializing Case...")
    from ai.investigation import initialize_case
    case = initialize_case("ORD-TEST2", st.session_state.orders["ORD-TEST2"])
    print("Case Summary Length:", len(case['summary']))
    print("LLM Audit Logs Count:", len(case['llm_audits']))
    
    print("Generating AI Draft...")
    from ai.llm.response_draft import generate_response_draft
    draft, log = generate_response_draft(st.session_state.orders["ORD-TEST2"], case, st.session_state.unstructured_evidence["ORD-TEST2"])
    print("Draft generated:", draft['draft'][:30], "...")
    
    print("Phase 5 Integration Test Passed!")
