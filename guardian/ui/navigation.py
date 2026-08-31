import streamlit as st

def sidebar_nav():
    with st.sidebar:
        st.markdown("<h2 style='text-align: center;'>GUARDIAN</h2>", unsafe_allow_html=True)
        st.markdown("<div style='text-align: center; color: #10B981; font-weight: bold; margin-bottom: 20px;'>● SYSTEM LIVE</div>", unsafe_allow_html=True)
        
        search = st.text_input("🔍 Search Guardian...", placeholder="Order ID, Customer ID...")
        if search:
            st.session_state.current_order = search
            st.session_state.active_page = "🔍 Order Investigation"
            
        st.markdown("---")
        
        pages = [
            "🏠 Command Center",
            "🛒 Customer Simulator",
            "⚡ Live Transactions",
            "🔍 Order Investigation",
            "📦 Delivery",
            "🕸️ Guardian Radar",
            "↩️ Returns",
            "🛡️ Chargebacks",
            "📄 Evidence Center",
            "📊 Model Performance",
            "⚙️ Policies",
            "🎬 Demo Mode"
        ]
        
        for p in pages:
            if st.button(p, use_container_width=True, type="primary" if st.session_state.active_page == p else "secondary"):
                st.session_state.active_page = p
                st.rerun()
