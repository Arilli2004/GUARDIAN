import streamlit as st
from ui.components import kpi_card

def render():
    st.title("Model Performance")
    st.markdown("Evaluated on Held-out Test Set")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi_card("Precision", "94.2%")
    with c2: kpi_card("Recall", "88.7%")
    with c3: kpi_card("F1 Score", "91.3%")
    with c4: kpi_card("False Positive Rate", "1.2%")
    
    st.markdown("---")
    st.subheader("Business Impact")
    col1, col2, col3 = st.columns(3)
    with col1: kpi_card("Missed Fraud Cost", "₹1,24,000", "color-high")
    with col2: kpi_card("False Positive Cost", "₹12,000", "color-low")
    with col3: kpi_card("Net Impact", "+₹11,48,500", "color-low")
