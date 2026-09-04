from ai.llm.provider import generate_llm_response
from ai.llm.grounding import build_grounding_context
from ai.llm.validation import validate_llm_output

def generate_response_draft(order, case_dict, unstructured_evidence=[]):
    """
    Generates a draft response for the merchant to review before sending to the customer.
    """
    context, source_map = build_grounding_context(order.get('order_id'), order, case_dict, unstructured_evidence)
    
    expected_schema = ["draft", "tone", "sources_used"]
    
    output, audit_log = generate_llm_response("response_draft", context)
    is_valid, error_msg = validate_llm_output(output, context, expected_schema)
    
    if not is_valid:
        return {"draft": "Error generating safe response.", "sources_used": []}, audit_log
        
    return output, audit_log
