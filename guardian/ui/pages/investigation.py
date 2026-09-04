import streamlit as st
from ui.components import kpi_card, format_currency
import pandas as pd
from ai.investigation import initialize_case, get_case
from ui.state import trigger_event, add_event
import datetime

def render():
    order_id = st.session_state.current_order
    order = st.session_state.orders.get(order_id, {})
    
    if not order:
        st.error(f"Order {order_id} not found.")
        return
        
    case = get_case(order_id)
    if not case and "ai_analysis" in order:
        case = initialize_case(order_id, order)
        
    # --- INVESTIGATION HEADER ---
    st.markdown(f"<h1>INVESTIGATION: {order_id}</h1>", unsafe_allow_html=True)
    st.markdown(f"**Customer:** {order.get('customer_id')} | **Product:** {order.get('product_name')} | **Amount:** ₹{order.get('amount')}")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: 
        risk = order.get('risk', 0)
        color = "color-critical" if risk > 80 else "color-high" if risk > 50 else "color-low"
        kpi_card("Risk Score", f"{risk}%", color)
    with c2: kpi_card("Decision", order.get('guardian_decision', 'APPROVE'))
    with c3: kpi_card("Status", order.get('order_status', 'Unknown'))
    with c4: kpi_card("Case Status", case['status'] if case else "N/A")
    
    st.markdown("---")
    
    t1, t2, t3, t4, t5 = st.tabs(["AI Summary & Actions", "Timeline & Events", "Intelligence & Network", "Evidence", "Exposure"])
    
    # --- T1: CASE SUMMARY & ACTIONS ---
    with t1:
        if case:
            c_left, c_right = st.columns([2, 1])
            with c_left:
                st.subheader("Grounded AI Case Summary")
                st.info(case['summary'].replace('\n', '\n\n'))
                
                st.subheader("Multi-Model Risk Profile")
                ai = order["ai_analysis"]
                rm1, rm2, rm3, rm4 = st.columns(4)
                rm1.metric("Fraud", f"{ai['fraud_probability']:.1%}")
                rm2.metric("Delivery", f"{ai['delivery_probability']:.1%}")
                rm3.metric("Return", f"{ai['return_probability']:.1%}")
                rm4.metric("Chargeback", f"{ai['chargeback_probability']:.1%}")
                
            with c_right:
                st.subheader("Analyst Actions")
                action_type = st.selectbox("Resolution Action", ["APPROVE", "DECLINE", "HOLD", "REQUEST EVIDENCE", "REFUND APPROVED"])
                notes = st.text_area("Case Notes")
                if st.button("Resolve Case", type="primary"):
                    case['status'] = "RESOLVED"
                    case['resolution'] = action_type
                    case['notes'] = notes
                    order['guardian_decision'] = action_type
                    add_event(f"👮 Analyst Resolved {order_id} -> {action_type}")
                    st.success("Case Resolved.")
                    st.rerun()
                    
                st.markdown("---")
                st.subheader("LLM Operations")
                if st.button("✨ Draft Response"):
                    from ai.llm.response_draft import generate_response_draft
                    draft, log = generate_response_draft(order, case, st.session_state.get('unstructured_evidence', {}).get(order_id, []))
                    case['draft'] = draft
                    case['llm_audits'].append(log)
                    st.rerun()
                    
                if 'draft' in case:
                    st.markdown("**AI Response Draft:**")
                    with st.expander("Review Draft", expanded=True):
                        edited_draft = st.text_area("Edit Draft", case['draft']['draft'], height=150)
                        if st.button("Approve & Send to Merchant"):
                            case['approved_draft'] = edited_draft
                            add_event(f"📝 AI Response Draft Approved for {order_id}")
                            st.success("Draft Sent.")
                            
                st.markdown("---")
                st.subheader("Guardian Copilot")
                with st.expander("Chat with Context", expanded=False):
                    if "copilot_history" not in st.session_state:
                        st.session_state.copilot_history = {}
                    if order_id not in st.session_state.copilot_history:
                        st.session_state.copilot_history[order_id] = []
                        
                    for msg in st.session_state.copilot_history[order_id]:
                        st.markdown(f"**{msg['role']}:** {msg['content']}")
                        
                    user_q = st.text_input("Ask about this case...")
                    if st.button("Ask") and user_q:
                        st.session_state.copilot_history[order_id].append({"role": "Analyst", "content": user_q})
                        
                        # Generate response
                        from ai.llm.provider import generate_llm_response
                        # Copilot context
                        copilot_ctx = {"case": case, "order": order, "query": user_q}
                        ans, log = generate_llm_response("copilot", copilot_ctx)
                        case['llm_audits'].append(log)
                        
                        st.session_state.copilot_history[order_id].append({"role": "Guardian", "content": ans.get("response", "I can only answer questions related to authorized evidence.")})
                        st.rerun()
        else:
            st.warning("No AI Analysis available for this order.")
            
    # --- T2: TIMELINE ---
    with t2:
        st.subheader("Chronological Timeline")
        for ev in reversed(order.get("timeline", [])):
            st.markdown(f"- **{ev}**")
        st.markdown("*(Note: Granular timestamps available via SQLite Delivery Events table)*")

    # --- T3: INTELLIGENCE ---
    with t3:
        st.subheader("Entity Intelligence")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Customer Intelligence")
            st.markdown(f"**ID:** {order.get('customer_id')}")
            st.markdown(f"**Segment:** {order.get('risk_status')}")
            st.markdown("History fetched via SQLite layer.")
            
        with col2:
            st.markdown("### Device & Address Intelligence")
            dev = order.get('device_id', 'DEV-00027')
            add = order.get('address_id', 'ADDR-0009')
            st.markdown(f"**Device ID:** {dev}")
            st.markdown(f"**Address ID:** {add}")
            
        if st.button("OPEN GRAPH IN RADAR"):
            st.session_state.active_page = "🕸️ Guardian Radar"
            st.rerun()

    # --- T4: EVIDENCE ---
    with t4:
        st.subheader("Evidence Pack")
        if case:
            st.markdown(f"**Evidence Strength:** {case['evidence']['strength']}")
            st.markdown(f"**Readiness Score:** {case['evidence']['readiness_score']:.1%}")
            st.markdown("---")
            for k, v in case['evidence']['items'].items():
                icon = "✅" if v == "AVAILABLE" else "❌" if v == "MISSING" else "➖"
                st.markdown(f"{icon} **{k.replace('_', ' ').title()}**: {v}")
                
            if case['evidence']['contradictions']:
                st.error("Contradictions Detected!")
                for c in case['evidence']['contradictions']:
                    st.markdown(f"- {c}")
        else:
            st.warning("No evidence pack generated.")

    # --- T5: EXPOSURE ---
    with t5:
        st.subheader("Financial Exposure Breakdown")
        if case:
            exp = case['exposure']
            e1, e2, e3 = st.columns(3)
            e1.metric("Current Order", f"₹{exp['current_order']:,.2f}")
            e2.metric("Linked Orders", f"₹{exp['linked_orders']:,.2f}")
            e3.metric("Total Potential Exposure", f"₹{exp['potential_exposure']:,.2f}")
            st.caption("Exposure is a synthetic analytical estimate based on linked transaction data.")
        else:
            st.warning("No exposure data calculated.")
