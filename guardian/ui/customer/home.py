import streamlit as st
import random
import sys
import os

# Ensure we can import from ai package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from ai.decision_engine import engine
from ui.state import trigger_event, add_event

def process_checkout(order_id, customer_id, product_id, product_name, amount):
    # Initialize basic order
    order = {
        "order_id": order_id, "customer_id": customer_id, "merchant_id": "M-NOVA",
        "product_id": product_id, "product_name": product_name,
        "amount": amount, "order_status": "PROCESSING", "payment_status": "PAID",
        "shipment_status": "PENDING", "delivery_status": "N/A", "delivery_attempts": 0,
        "return_status": "NONE", "refund_status": "NONE", "chargeback_status": "NONE",
        "timeline": ["ORDER_CREATED", "PAYMENT_CONFIRMED"]
    }
    
    # 1. New Order Event
    add_event(f"⚡ New transaction received: {order_id} (₹{amount})")
    
    # 2. Extract Features & Run AI
    add_event(f"🧠 Guardian AI Analyzing {order_id}...")
    ai_result = engine.analyze_order(order)
    
    # 3. Apply AI Results
    order["guardian_decision"] = ai_result["decision"]
    order["risk_status"] = ai_result["risk_level"]
    order["risk"] = int(ai_result["fraud_probability"] * 100)
    order["ai_analysis"] = ai_result # Store full result for Analyst Portal
    
    # Event logs mimicking reality
    add_event(f"📊 Risk Model Executed: {order['risk']}% Fraud Probability")
    
    if order["risk_status"] in ["HIGH", "CRITICAL"]:
        add_event(f"🔴 Network risk detected. Case escalated: {order['guardian_decision']}")
    else:
        order["order_status"] = "APPROVED"
        add_event(f"🟢 Order {order_id} auto-approved.")
        
    st.session_state.orders[order_id] = order
    st.session_state.current_order = order_id
    st.success(f"✓ Order Confirmed! Order ID: {order_id}")

def render():
    st.markdown("<div style='background: #fff; padding: 20px; border-radius: 8px; color: #000;'>", unsafe_allow_html=True)
    st.markdown("<h1>NOVA STORE</h1><p>Modern E-Commerce Experience</p>", unsafe_allow_html=True)
    st.markdown("</div><br>", unsafe_allow_html=True)
    
    st.header("Featured Products")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Premium Smartphone")
        st.markdown("₹79,999")
        st.markdown("⭐ 4.8 / 5.0")
        if st.button("BUY NOW - NORMAL (₹79,999)", key="buy_1"):
            order_id = f"ORD-{random.randint(90000, 99999)}"
            process_checkout(order_id, "C-NEW", "P-SMARTPHONE", "Premium Smartphone", 79999)
            
    with c2:
        st.markdown("### Budget Smartphone")
        st.markdown("₹24,999")
        st.markdown("⭐ 4.2 / 5.0")
        if st.button("BUY NOW - SUSPICIOUS (₹24,999)", key="buy_2"):
            order_id = f"ORD-{random.randint(90000, 99999)}"
            process_checkout(order_id, "C-SUSP", "P-BUDGET", "Budget Smartphone", 24999)
