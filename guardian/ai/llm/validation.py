def validate_llm_output(output, context, expected_schema):
    """
    Ensures LLM output matches required schema and does not invent source IDs or amounts.
    """
    # Check schema keys
    for key in expected_schema:
        if key not in output:
            return False, f"Missing required key: {key}"
            
    # Validate source IDs exist in grounding context
    if "source_ids" in output:
        valid_sources = context.get('sources', {}).keys()
        for sid in output["source_ids"]:
            if sid not in valid_sources:
                return False, f"Hallucinated Source ID: {sid}"
                
    # Financial grounding check (simple)
    if "financial_exposure" in output:
        expected_exposure = context.get('case', {}).get('exposure', {}).get('potential_exposure', 0)
        if float(output["financial_exposure"]) != float(expected_exposure):
            return False, f"Hallucinated financial exposure: {output['financial_exposure']} vs {expected_exposure}"
            
    return True, "Valid"
