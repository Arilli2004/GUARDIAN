import sys
import os
import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from database.queries import get_customer_history, get_device_history, get_address_history
from ai.evidence import evaluate_evidence
from ai.exposure import calculate_exposure
from ai.response import generate_recommendation
from ai.case_summary import generate_case_summary
import streamlit as st

def initialize_case(order_id, order_dict):
    """
    Creates the complete investigation context.
    Aggregates historical lookups, evidence, exposure, and case summary.
    """
    if "ai_analysis" not in order_dict:
        # Fallback if AI wasn't triggered
        return None
        
    ai = order_dict["ai_analysis"]
    cust_id = order_dict.get("customer_id")
    device_id = order_dict.get("device_id", "DEV-00027") # Mock fallback
    
    # 1. Evidence
    evidence = evaluate_evidence(order_id, order_dict)
    
    # 2. Exposure
    exposure = calculate_exposure(order_id, order_dict.get("amount", 0), cust_id, device_id)
    
    # 3. Recommendation
    rec = generate_recommendation(ai, evidence, exposure, order_dict.get("order_status"))
    
    # 4. Summary
    unstructured = st.session_state.get('unstructured_evidence', {}).get(order_id, [])
    case_context_dict = {
        'recommendation': rec,
        'exposure': exposure,
        'evidence': evidence,
        'ai_analysis': ai
    }
    summary, audit_log = generate_case_summary(order_dict, case_context_dict, unstructured)
    
    # Assemble Case
    case = {
        "case_id": f"CASE-{order_id}",
        "order_id": order_id,
        "status": "OPEN",
        "opened_at": datetime.datetime.now().isoformat(),
        "evidence": evidence,
        "exposure": exposure,
        "recommendation": rec,
        "summary": summary,
        "llm_audits": [audit_log]
    }
    
    # Save to session_state
    if "cases" not in st.session_state:
        st.session_state.cases = {}
    st.session_state.cases[order_id] = case
    
    return case

def get_case(order_id):
    if "cases" in st.session_state and order_id in st.session_state.cases:
        return st.session_state.cases[order_id]
    return None
