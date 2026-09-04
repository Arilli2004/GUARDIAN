import streamlit as st

st.set_page_config(page_title="GUARDIAN Ecosystem", layout="wide", page_icon="🛡️")

from ui.theme import apply_theme
from ui.state import init_state
from ui.navigation import sidebar_nav

# Analyst pages (existing)
import ui.pages.command_center as command_center
import ui.pages.live_transactions as live_transactions
import ui.pages.investigation as investigation
import ui.pages.delivery as delivery
import ui.pages.radar as radar
import ui.pages.returns as returns
import ui.pages.chargebacks as chargebacks
import ui.pages.evidence as evidence
import ui.pages.metrics as metrics
import ui.pages.policies as policies
import ui.pages.demo as demo
import ui.pages.disputes as disputes

# Customer pages
import ui.customer.home as c_home
import ui.customer.orders as c_orders
import ui.customer.tracking as c_tracking

# Merchant pages
import ui.merchant.overview as m_overview
import ui.merchant.orders as m_orders
import ui.merchant.order_details as m_order_details
import ui.merchant.delivery as m_delivery

apply_theme()
init_state()

def render_portal_selector():
    st.markdown("<h1 style='text-align: center; margin-top: 50px;'>🛡️ GUARDIAN</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #888;'>AI TRANSACTION RISK MANAGER</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Protect every transaction lifecycle.</p>", unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.markdown("<div style='background: #1E1E1E; padding: 30px; border-radius: 12px; text-align: center; border: 1px solid #333;'>", unsafe_allow_html=True)
        st.markdown("<h2>🛒 CUSTOMER</h2>", unsafe_allow_html=True)
        st.markdown("<p>Shop & Track</p><br>", unsafe_allow_html=True)
        if st.button("ENTER CUSTOMER PORTAL", use_container_width=True):
            st.session_state.current_portal = "customer"
            st.session_state.active_page = "Store Home"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown("<div style='background: #1E1E1E; padding: 30px; border-radius: 12px; text-align: center; border: 1px solid #333;'>", unsafe_allow_html=True)
        st.markdown("<h2>🏪 MERCHANT</h2>", unsafe_allow_html=True)
        st.markdown("<p>Manage Orders & Operations</p><br>", unsafe_allow_html=True)
        if st.button("ENTER MERCHANT PORTAL", use_container_width=True):
            st.session_state.current_portal = "merchant"
            st.session_state.active_page = "Merchant Overview"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with c3:
        st.markdown("<div style='background: #1E1E1E; padding: 30px; border-radius: 12px; text-align: center; border: 1px solid #333;'>", unsafe_allow_html=True)
        st.markdown("<h2>🛡️ GUARDIAN</h2>", unsafe_allow_html=True)
        st.markdown("<p>Detect & Investigate</p><br>", unsafe_allow_html=True)
        if st.button("ENTER ANALYST PORTAL", use_container_width=True):
            st.session_state.current_portal = "analyst"
            st.session_state.active_page = "🖥️ Command Center"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.current_portal is None:
    render_portal_selector()
else:
    sidebar_nav()
    page = st.session_state.active_page
    
    # Routing
    if st.session_state.current_portal == "customer":
        if page == "Store Home": c_home.render()
        elif page == "My Orders": c_orders.render()
        elif page == "Tracking": c_tracking.render()
        else: c_home.render()
        
    elif st.session_state.current_portal == "merchant":
        if page == "Merchant Overview": m_overview.render()
        elif page == "Order Management": m_orders.render()
        elif page == "Order Details": m_order_details.render()
        elif page == "Delivery Operations": m_delivery.render()
        else: m_overview.render()
        
    else: # Analyst
        if page == "🖥️ Command Center": command_center.render()
        elif page == "⚡ Live Transactions": live_transactions.render()
        elif page == "🔍 Order Investigation": investigation.render()
        elif page == "⚖️ Dispute Center": disputes.render()
        elif page == "📦 Delivery Risk": delivery.render()
        elif page == "🕸️ Guardian Radar": radar.render()
        elif page == "🔄 Returns": returns.render()
        elif page == "💸 Chargebacks": chargebacks.render()
        elif page == "📑 Evidence Center": evidence.render()
        elif page == "📈 Model Performance": metrics.render()
        elif page == "📜 Policies": policies.render()
        elif page == "🧪 Demo Mode": demo.render()
        else: command_center.render()
