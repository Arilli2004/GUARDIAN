# PHASE 5 LLM ARCHITECTURE

## 1. Provider Abstraction
The system utilizes `guardian/ai/llm/provider.py` as the entrypoint for all generative requests. This abstraction ensures Guardian is not tightly coupled to a single vendor.
- `generate_llm_response(prompt_type, context)`

## 2. Deterministic Fallback
If an LLM provider is unavailable (e.g., missing API keys), the `_mock_llm_call()` method kicks in. It returns the exact same structured JSON schema as a live LLM, generated deterministically from the Phase 4 logic. This guarantees the UI and analyst workflows never crash.

## 3. Strict Context Bounds
The LLM is completely unaware of the broader SQLite database or global session state. It receives only a constrained dictionary built by `build_grounding_context()`.

## 4. Source Attribution
Evidence is injected with deterministic Source IDs (`E01`, `E02`). The LLM is instructed to append these tags to its output facts, enabling analysts to trace claims back to their origin.

## 5. Output Validation
All LLM JSON output passes through `guardian/ai/llm/validation.py`. This step ensures:
- Required schema fields exist.
- Emitted Source IDs match injected Context Source IDs (preventing hallucinated sources).
- Core financial figures (e.g., exposure) exactly match the structured risk engine output.
