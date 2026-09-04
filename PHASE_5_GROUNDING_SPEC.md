# PHASE 5 GROUNDING SPECIFICATION

## Data Boundary
The LLM is restricted from accessing live Streamlit session state or database cursors.

## Source Attribution Mechanism
When `initialize_case()` is invoked, Guardian packages structural network variables and unstructured text notes into an ephemeral `Context` dictionary.
During this process, `build_grounding_context()` loops through all evidence items (e.g., Delivery Status, Network Flags, Customer Text) and dynamically assigns them ascending identifiers (`E01`, `E02`, `E03`).

## Fact vs Claim Handling
- **Facts:** Derived strictly from the Phase 3 inference models or the Phase 4 structured database layer (e.g., "Device is linked to 6 accounts"). These are passed to the LLM under the `STRUCTURED_FACT` key.
- **Claims:** Unstructured text submitted by humans (e.g., "Phone arrived broken"). These are passed to the LLM under the `UNSTRUCTURED_CLAIM` key.

The LLM is strictly instructed (and schema-bound) to output Claims in a separate array (`customer_claims`) from Verified Facts (`verified_facts`).
