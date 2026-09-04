# PHASE 4 CASE MANAGEMENT & AUDIT LOGGING

## 1. Case Lifecycle
Cases enter the system as `OPEN` when initialized during an Investigation request.
Analysts evaluate the Case context and determine a `Resolution`.
Valid resolutions (from the Response Recommendation Engine) include:
- `APPROVE`
- `DECLINE`
- `HOLD`
- `REQUEST EVIDENCE`
- `MANUAL REVIEW` (Initial triage state)

Once an action is submitted via the UI, the Case transitions to `RESOLVED`.

## 2. Shared State Updates
Resolving a Case synchronously updates `st.session_state.orders[order_id]["guardian_decision"]`. This ensures the Merchant Portal accurately reflects the human-approved decision.

## 3. Audit Logging
Every case resolution triggers an Audit log via `trigger_event()`:
`👮 Analyst Resolved [ORDER] -> [ACTION]`
This is preserved in the global event timeline for tracking operator actions.

## 4. Command Center Queueing
The Command Center queue filters active Cases by `status != 'RESOLVED'`, ensuring analysts focus only on pending high-risk incidents. It also summarizes the Financial Exposure of all Open Cases to prioritize operational focus.
