# PHASE 5 DISPUTE WORKFLOW

The lifecycle of a dispute moves synchronously across the 3 portals.

## 1. Customer Initiation
**Portal:** Customer (`ui/customer/orders.py`)
- Customer selects "Report Issue / Dispute" on an order.
- Submits an unstructured message (e.g., "I never received the package").
- Guardian logs this as `UNSTRUCTURED_EVIDENCE` with the tag `CUSTOMER_DISPUTE`.

## 2. Analyst Triage
**Portal:** Guardian Analyst (`ui/pages/disputes.py`)
- Analyst views the Dispute Center queue.
- Opens the specific Order Investigation Workspace.
- Clicks "✨ Draft Response" to leverage the LLM for drafting a grounded merchant response based on the case summary and unstructured claims.
- Edits (if necessary) and **Approves** the draft.

## 3. Merchant Resolution
**Portal:** Merchant (`ui/merchant/order_details.py`)
- Merchant sees an active Dispute warning on the Order Details.
- Reviews the Analyst-approved AI response draft.
- Has the option to:
  a) **Send to Customer & Resolve** (Uses the drafted text).
  b) **Approve Refund instead** (Bypasses text, issues financial resolution).
- Either action updates the `guardian_decision` flag.

## 4. Customer Finalization
**Portal:** Customer
- Customer sees the updated `guardian_decision` resolving the dispute (e.g., "REFUND APPROVED").
