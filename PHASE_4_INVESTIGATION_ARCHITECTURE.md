# PHASE 4 INVESTIGATION ARCHITECTURE

## 1. Unified Case Model
The investigation architecture centers on a new Case entity, generated dynamically by `guardian.ai.investigation.initialize_case()`. 
A Case bundles:
- `order_id`
- `ai_analysis` (from Phase 3)
- `evidence` (from Evidence Engine)
- `exposure` (from Exposure Engine)
- `summary` (from Grounded AI)
- `recommendation` (from Response Engine)

## 2. Orchestration Flow
When a transaction is generated in the Customer Portal (`trigger_event`), the AI Decision Engine assigns an initial risk score.
When an Analyst opens the Order Investigation Workspace, the Facade:
1. Queries historical SQLite context (Device, Address, Rings).
2. Calculates current Evidence Readiness.
3. Calculates total Network Exposure.
4. Deterministically generates a Case Summary.
5. Saves the case state in `st.session_state.cases`.

## 3. Data Query Layer
Raw SQL was abstracted away into `guardian.database.queries`. Functions like `get_abuse_ring_context(customer_id)` allow targeted, performant lookups of Phase 2 dataset tables (`orders`, `returns`, `chargebacks`, `delivery_events`, `abuse_rings`) without leaking logic into UI components.
