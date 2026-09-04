import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')))
from ai.evidence import evaluate_evidence

def build_grounding_context(order_id, order_dict, case_dict, unstructured_evidence=[]):
    """
    Constructs the exact bounded context allowed for LLM inference.
    Assigns strict Source IDs to all evidence items.
    """
    source_map = {}
    idx = 1
    
    # Structured Evidence
    structured_ev = case_dict.get('evidence', {}).get('items', {})
    for k, v in structured_ev.items():
        if v == "AVAILABLE":
            sid = f"E{idx:02d}"
            source_map[sid] = {"type": "STRUCTURED_FACT", "detail": f"{k} is verified and AVAILABLE."}
            idx += 1
            
    # Unstructured Evidence
    for u in unstructured_evidence:
        sid = f"E{idx:02d}"
        source_map[sid] = {
            "type": "UNSTRUCTURED_CLAIM" if u['author_type'] == "CUSTOMER" else "UNSTRUCTURED_NOTE",
            "content": u['content'],
            "author": u['author_type'],
            "timestamp": u['timestamp']
        }
        idx += 1

    context = {
        "order": {
            "order_id": order_dict.get('order_id'),
            "amount": order_dict.get('amount'),
            "status": order_dict.get('order_status'),
            "delivery_status": order_dict.get('delivery_status'),
        },
        "case": {
            "risk_level": case_dict.get('recommendation', {}).get('priority', 'LOW'),
            "exposure": case_dict.get('exposure', {})
        },
        "sources": source_map
    }
    
    return context, source_map

def extract_claims(text_content):
    """
    In a real LLM setup, this would ask the LLM to extract claims.
    Here we do a simple heuristic for the fallback.
    """
    claims = []
    if "never received" in text_content.lower() or "not received" in text_content.lower():
        claims.append("Package not received")
    if "damaged" in text_content.lower():
        claims.append("Item damaged")
    if "wrong" in text_content.lower():
        claims.append("Wrong item")
    return claims
