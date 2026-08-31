import streamlit as st

def render():
    st.title("Open Chargebacks")
    st.table([
        {"Case": "CB-18291", "Order": "ORD-82921", "Amount": "₹79,999", "Reason Code": "13.1", "Evidence": "80%", "Status": "OPEN"}
    ])
