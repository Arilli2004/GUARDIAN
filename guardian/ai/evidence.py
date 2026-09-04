import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from database.queries import get_delivery_history, get_return_history, get_chargeback_history, get_evidence_context

def evaluate_evidence(order_id, order_dict):
    """Gathers structured evidence and identifies gaps or contradictions."""
    ev = {
        "order_confirmation": "AVAILABLE",
        "payment_confirmation": "AVAILABLE" if order_dict.get('payment_status') == "PAID" else "MISSING",
        "delivery_proof": "MISSING",
        "return_inspection": "NOT_APPLICABLE"
    }
    
    delivery_hist = get_delivery_history(order_id)
    if any(e['event_type'] == 'DELIVERED' for e in delivery_hist):
        ev['delivery_proof'] = "AVAILABLE"
        
    return_hist = get_return_history(order_id)
    if return_hist:
        ev['return_inspection'] = "MISSING" # Usually starts missing until requested
        
    db_evidence = get_evidence_context(order_id)
    for e in db_evidence:
        key = e['evidence_type'].lower()
        if key in ev:
            ev[key] = "AVAILABLE" if e['available'] else "MISSING"
            
    # Contradictions
    contradictions = []
    chargeback_hist = get_chargeback_history(order_id)
    if chargeback_hist:
        cb = chargeback_hist[0]
        if cb['reason_code'] == 'PRODUCT_NOT_RECEIVED' and ev['delivery_proof'] == 'AVAILABLE':
            contradictions.append("Records are inconsistent with the reported claim: Customer claims product not received, but delivery proof is available.")
            
    # Calculate Evidence Readiness
    applicable = [v for k, v in ev.items() if v != "NOT_APPLICABLE"]
    available = [v for v in applicable if v == "AVAILABLE"]
    readiness = len(available) / len(applicable) if applicable else 1.0
    
    return {
        "items": ev,
        "contradictions": contradictions,
        "readiness_score": readiness,
        "strength": "STRONG" if readiness == 1.0 else "MODERATE" if readiness >= 0.5 else "WEAK"
    }
