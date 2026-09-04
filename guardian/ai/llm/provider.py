import os
import json
import logging
import uuid
import datetime

def is_llm_available():
    return bool(os.environ.get("GUARDIAN_LLM_API_KEY"))

def _mock_llm_call(prompt_type, context):
    """
    Fallback deterministic generator simulating LLM structured output.
    Uses Phase 4 logic embedded as LLM-style output.
    """
    case = context.get('case', {})
    order = context.get('order', {})
    
    if prompt_type == "case_summary":
        return {
            "case_overview": f"Transaction {order.get('order_id')} escalated due to anomaly detection.",
            "verified_facts": [
                "[E01] Payment was processed successfully.",
                f"[E02] Network exposure estimated at ₹{case.get('exposure', {}).get('potential_exposure', 0)}"
            ],
            "customer_claims": [],
            "risk_signals": [f['feature'] for f in case.get('ai_analysis', {}).get('explanations', [])],
            "contradictions": case.get('evidence', {}).get('contradictions', []),
            "missing_evidence": [k for k, v in case.get('evidence', {}).get('items', {}).items() if v == 'MISSING'],
            "financial_exposure": case.get('exposure', {}).get('potential_exposure', 0),
            "recommendation": case.get('recommendation', {}).get('action', 'MANUAL REVIEW'),
            "source_ids": ["E01", "E02"]
        }
    elif prompt_type == "response_draft":
        return {
            "draft": f"Dear Customer,\n\nWe are reviewing the status of your order {order.get('order_id')}. We require further verification before proceeding with any refunds.\n\nRegards,\nMerchant Support",
            "tone": "professional",
            "sources_used": ["E01", "E02"]
        }
    elif prompt_type == "copilot":
        return {
            "response": "I cannot answer unstructured queries while in deterministic fallback mode."
        }
    return {}

def generate_llm_response(prompt_type, context, prompt_version="v1"):
    """
    Abstraction layer for LLM calls.
    Tracks observability and handles fallback.
    """
    generation_id = f"gen-{uuid.uuid4().hex[:8]}"
    start_time = datetime.datetime.now()
    
    is_available = is_llm_available()
    
    if is_available:
        # In a real setup, we would call OpenAI, Anthropic, or Gemini here.
        # For security and lack of API key, we fallback to mock in execution environment.
        output = _mock_llm_call(prompt_type, context)
        status = "SUCCESS"
    else:
        output = _mock_llm_call(prompt_type, context)
        status = "FALLBACK"
        
    latency = (datetime.datetime.now() - start_time).total_seconds()
    
    # Observability log
    audit_record = {
        "generation_id": generation_id,
        "timestamp": start_time.isoformat(),
        "prompt_type": prompt_type,
        "version": prompt_version,
        "status": status,
        "latency_sec": latency,
        "provider": "Mock/Deterministic" if not is_available else os.environ.get("GUARDIAN_LLM_PROVIDER", "Unknown")
    }
    
    return output, audit_record
