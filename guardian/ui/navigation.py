import streamlit as st

def sidebar_nav():
    with st.sidebar:
        st.markdown("<h2 style='text-align: center;'>GUARDIAN</h2>", unsafe_allow_html=True)
        
        # Global search
        search = st.text_input("🔍 Global Search...", placeholder="Order ID...")
        if search:
            if search in st.session_state.orders:
                st.session_state.current_order = search
                if st.session_state.current_portal == "customer":
                    st.session_state.active_page = "Tracking"
                elif st.session_state.current_portal == "merchant":
                    st.session_state.active_page = "Order Details"
                else:
                    st.session_state.active_page = "🔍 Order Investigation"
            else:
                st.error("Not found.")

        st.markdown("---")
        
        # Portal Switcher
        st.markdown("**CURRENT PORTAL**")
        portal = st.selectbox(
            "Switch Portal",
            options=["Customer", "Merchant", "Guardian Analyst"],
            index=["customer", "merchant", "analyst"].index(st.session_state.current_portal) if st.session_state.current_portal else 2
        )
        
        new_portal = {"Customer": "customer", "Merchant": "merchant", "Guardian Analyst": "analyst"}[portal]
        
        if new_portal != st.session_state.current_portal:
            st.session_state.current_portal = new_portal
            if new_portal == "customer":
                st.session_state.active_page = "Store Home"
            elif new_portal == "merchant":
                st.session_state.active_page = "Merchant Overview"
            else:
                st.session_state.active_page = "🖥️ Command Center"
            st.rerun()

        st.markdown("---")

        if st.session_state.current_portal == "customer":
            pages = ["Store Home", "My Orders", "Tracking"]
        elif st.session_state.current_portal == "merchant":
            pages = ["Merchant Overview", "Order Management", "Order Details", "Delivery Operations", "Returns & Refunds", "Guardian Alerts"]
        else:
            pages = [
                "🖥️ Command Center",
                "⚡ Live Transactions",
                "🔍 Order Investigation",
                "⚖️ Dispute Center",
                "📦 Delivery Risk",
                "🕸️ Guardian Radar",
                "🔄 Returns",
                "💸 Chargebacks",
                "📑 Evidence Center",
                "📈 Model Performance",
                "📜 Policies",
                "🧪 Demo Mode"
            ]
            
        for p in pages:
            if st.button(p, use_container_width=True, type="primary" if st.session_state.active_page == p else "secondary"):
                st.session_state.active_page = p
                st.rerun()
                
        st.markdown("---")
        if st.button("Exit Portals"):
            st.session_state.current_portal = None
            st.rerun()
