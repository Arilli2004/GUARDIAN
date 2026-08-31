import streamlit as st

def render():
    st.title("Return Requests")
    st.table([
        {"Return ID": "RET-101", "Order": "ORD-82921", "Amount": "₹24,999", "Risk": "82%", "Status": "REVIEW", "Action": "Verify"},
        {"Return ID": "RET-102", "Order": "ORD-10001", "Amount": "₹2,499", "Risk": "5%", "Status": "AUTO-ACCEPT", "Action": "None"}
    ])
