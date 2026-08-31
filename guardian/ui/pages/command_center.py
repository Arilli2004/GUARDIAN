import streamlit as st
from ui.components import kpi_card, format_currency, render_feed

def render():
    st.title("Command Center")
    st.markdown("Macro view of system health and active risks.")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi_card("Protected ₹", format_currency(st.session_state.protected_money), "color-low")
    with c2: kpi_card("High-Risk Transactions", "14", "color-critical")
    with c3: kpi_card("Active Orders", "1,245")
    with c4: kpi_card("Delivery Issues", "8", "color-medium")
    
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader("Recent High-Risk Transactions")
        st.table([
            {"Order": "ORD-82921", "Customer": "C-18291", "Amount": "₹24,999", "Risk": "94%", "Status": "MANUAL REVIEW"},
            {"Order": "ORD-81102", "Customer": "C-11002", "Amount": "₹12,499", "Risk": "88%", "Status": "HOLD"},
            {"Order": "ORD-79921", "Customer": "C-09921", "Amount": "₹4,999", "Risk": "72%", "Status": "VERIFY"}
        ])
    with col2:
        render_feed()
