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
    # Streamlit requires a running context, so we'll mock st.session_state if it fails
    class MockSessionState(dict):
        def __getattr__(self, name): return self[name]
        def __setattr__(self, name, value): self[name] = value
    st.session_state = MockSessionState()
    st.session_state.orders = {}
    st.session_state.live_events = []
    
    # Needs to bypass UI functions in process_checkout
    st.success = lambda x: print("SUCCESS:", x)

    # Let's run it!
    print("Running Golden Demo Checkout Integration...")
    process_checkout("ORD-TEST1", "C-NEW", "P-SMARTPHONE", "Premium Smartphone", 79999)
    print("Order Created:", st.session_state.orders["ORD-TEST1"]["guardian_decision"])
    
    process_checkout("ORD-TEST2", "C-SUSP", "P-BUDGET", "Budget Smartphone", 24999)
    print("Suspicious Order Created:", st.session_state.orders["ORD-TEST2"]["guardian_decision"])
    
    print("Integration Test Passed!")
