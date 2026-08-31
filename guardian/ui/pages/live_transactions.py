import streamlit as st

def render():
    st.title("Live Transactions")
    st.markdown("Real-time view of all incoming transactions.")
    
    col1, col2, col3 = st.columns(3)
    with col1: st.text_input("Filter by Order ID")
    with col2: st.selectbox("Filter by Risk", ["All", "Critical", "High", "Medium", "Low"])
    with col3: st.selectbox("Filter by Status", ["All", "Approved", "Manual Review", "Hold"])
    
    st.table([
        {"Order": "ORD-82921", "Customer": "C-18291", "Amount": "₹24,999", "Risk": "94%", "Delivery": "Delayed", "Return": "-", "Status": "MANUAL REVIEW", "Action": "Review"},
        {"Order": "ORD-10001", "Customer": "C-10001", "Amount": "₹2,499", "Risk": "12%", "Delivery": "On Track", "Return": "-", "Status": "APPROVED", "Action": "None"},
        {"Order": "ORD-30021", "Customer": "C-30021", "Amount": "₹79,999", "Risk": "20%", "Delivery": "Delayed", "Return": "-", "Status": "APPROVED", "Action": "Extend 48h"},
        {"Order": "ORD-40021", "Customer": "C-40021", "Amount": "₹79,999", "Risk": "15%", "Delivery": "Failed", "Return": "-", "Status": "APPROVED", "Action": "Refund"}
    ])
