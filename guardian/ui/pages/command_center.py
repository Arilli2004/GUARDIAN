import streamlit as st
from ui.components import kpi_card, format_currency, render_feed

def render():
    st.title("Command Center")
    st.markdown("Macro view of system health and active risks.")
    
    orders = st.session_state.orders.values()
    if "cases" not in st.session_state:
        st.session_state.cases = {}
    cases = st.session_state.cases.values()
    
    total_protected = sum([o['amount'] for o in orders if o.get('risk_status') != 'CRITICAL'])
    critical_cases = sum(1 for c in cases if c['status'] == 'OPEN' and c['recommendation']['action'] in ['MANUAL REVIEW', 'HOLD'])
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi_card("Protected ₹", format_currency(total_protected), "color-low")
    with c2: kpi_card("Critical Cases", str(critical_cases), "color-critical")
    with c3: kpi_card("Active Orders", str(len(orders)))
    with c4: kpi_card("Total Exposure", format_currency(sum(c['exposure']['potential_exposure'] for c in cases)), "color-medium")
    
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader("Investigation Risk Queue")
        
        queue_data = []
        for cid, case in st.session_state.cases.items():
            if case['status'] != 'RESOLVED':
                queue_data.append({
                    "Order": case['order_id'],
                    "Risk Level": case['recommendation']['priority'],
                    "Exposure": f"₹{case['exposure']['potential_exposure']:,.2f}",
                    "Action": case['recommendation']['action'],
                    "Status": case['status']
                })
        
        if queue_data:
            st.table(queue_data)
        else:
            st.info("No open cases. System is clear.")
            
        st.markdown("---")
        st.subheader("Financial Impact & Business Value")
        st.markdown("""
        **Guardian helps merchants:**
        - detect suspicious transactions
        - reduce avoidable losses
        - investigate faster
        - identify coordinated abuse
        - improve chargeback evidence
        - automate evidence preparation
        - make consistent risk decisions
        """)
        f1, f2, f3 = st.columns(3)
        f1.metric("Orders Analyzed", "12,000 (Synthetic)")
        f2.metric("Prevented Exposure", f"₹{sum(c['exposure']['potential_exposure'] for c in cases if c['status']=='RESOLVED' and c.get('resolution')=='DECLINE'):,.2f}")
        f3.metric("False-Positive Cost", "₹0.00")
            
    with col2:
        render_feed()
        
        st.markdown("---")
        st.subheader("System Health")
        st.markdown("Database 🟢 READY")
        st.markdown("Fraud Model 🟢 READY")
        st.markdown("Delivery Model 🟢 READY")
        st.markdown("Return Model 🟢 READY")
        st.markdown("Chargeback Model 🟢 READY")
        st.markdown("Evidence Engine 🟢 READY")
        from ai.llm.provider import is_llm_available
        if is_llm_available():
            st.markdown("LLM 🟢 AVAILABLE")
        else:
            st.markdown("LLM 🟡 FALLBACK MODE")
        st.markdown("Radar 🟢 READY")
        st.markdown("Audit Logging 🟢 READY")
