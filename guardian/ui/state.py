import streamlit as st

def init_state():
    if "active_page" not in st.session_state:
        st.session_state.active_page = "🏠 Command Center"
    if "protected_money" not in st.session_state:
        st.session_state.protected_money = 1284500
    if "exposure" not in st.session_state:
        st.session_state.exposure = 98400
    if "live_events" not in st.session_state:
        st.session_state.live_events = [
            {"time": "09:15:01", "msg": "⚡ System Initialized"},
        ]
    if "current_order" not in st.session_state:
        st.session_state.current_order = "ORD-82921"
    
    if "orders" not in st.session_state:
        st.session_state.orders = {
            "ORD-82921": {"customer": "C-18291", "amount": 24999, "risk": 94, "delivery": "Delayed", "return": "-", "status": "MANUAL REVIEW", "action": "Review"},
            "ORD-10001": {"customer": "C-10001", "amount": 2499, "risk": 12, "delivery": "On Track", "return": "-", "status": "APPROVED", "action": "None"},
            "ORD-30021": {"customer": "C-30021", "amount": 79999, "risk": 20, "delivery": "Delayed", "return": "-", "status": "APPROVED", "action": "Extend 48h"},
            "ORD-40021": {"customer": "C-40021", "amount": 79999, "risk": 15, "delivery": "Failed", "return": "-", "status": "APPROVED", "action": "Refund"}
        }
