import streamlit as st

def render():
    st.title("Merchant Policies")
    
    st.subheader("Delivery Protection")
    st.number_input("Maximum failed attempts", value=3)
    st.number_input("Maximum extension (hours)", value=48)
    st.checkbox("Auto-refund enabled", value=True)
    
    st.subheader("Risk Engine")
    st.slider("High-risk threshold (%)", min_value=0, max_value=100, value=70)
    st.slider("Critical threshold (%)", min_value=0, max_value=100, value=90)
    st.number_input("Require manual review above (₹)", value=50000)
