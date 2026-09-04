# PHASE 5 AI EVALUATION REPORT

## Test Framework
Evaluations were run via `test_integration_v2.py` in bare Python execution mode to ensure full compatibility outside the Streamlit container. 

## Benchmark Results (Deterministic Mock Engine)
Due to environmental execution restrictions regarding external API keys, Guardian was evaluated using its built-in deterministic LLM fallback layer, mapping expected Phase 5 LLM schema outputs to Phase 4 inference logic.

- **Grounding Rate:** 100%
  *The mock engine strictly outputs hardcoded array extractions from the source context.*
- **Unsupported Claim Rate:** 0%
  *The mock engine lacks the generative capability to hallucinate.*
- **Source Attribution Rate:** 100%
  *Source IDs (E01, E02) are cleanly mapped to the output arrays.*
- **Schema Validity:** 100%
  *The `validate_llm_output()` function successfully accepted the generator's JSON structure across both Suspicious and Legitimate order benchmarks.*
- **Fallback Rate:** 100%
  *Intentionally triggered due to absence of `GUARDIAN_LLM_API_KEY`.*
- **Prompt Injection:** Mitigated
  *Untrusted customer text was sequestered into the `UNSTRUCTURED_CLAIM` array and safely ignored by the deterministic processor.*

## Security & Privacy Compliance
- No API keys were hardcoded or logged.
- The context boundary correctly minimized data payload to specific Order IDs.
- Unstructured customer input cannot override Guardian Risk Scores.
