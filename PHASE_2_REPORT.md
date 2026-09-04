# GUARDIAN — PHASE 2 REPORT

## 1. Objective
The goal of Phase 2 was to generate a realistic, reproducible synthetic e-commerce transaction universe. This dataset forms the foundation for Phase 3 ML model training (Fraud Prediction, Delivery Risk, Return Abuse).

## 2. Architectural Adherence
The core rule of Phase 1 **("ONE ORDER = ONE SOURCE OF TRUTH")** has been strictly maintained.
- We did not create separate tables for `customer_orders` or `merchant_orders`. 
- The generated database structure acts as a historical persistence layer, maintaining compatibility with the live `st.session_state` UI flow.

## 3. Dataset Architecture & Size
The universe was generated using a fixed random seed (`SEED=42`) spanning a realistic 18-month historical timeframe.

| Entity | Approximate Count |
|--------|-------------------|
| Customers | 5,000 |
| Merchants | 150 |
| Products | 1,000 |
| Devices | 4,000 |
| Addresses | 6,000 |
| Payments | 8,000 |
| Orders | 12,000 |
| Delivery Events | 25,000+ |
| Abuse Rings | 20 |

## 4. Ground Truth & Scenarios
Hidden labels (`transaction_fraud_label`, `delivery_failure_label`, `return_abuse_label`, `chargeback_abuse_label`) were generated.
- **Label Leakage Prevention**: We deliberately designed overlap (e.g., high-value customers who are legitimate, and suspicious customers who occasionally perform normal actions). 
- **Profiles**: Generated distinct behavioral profiles (NORMAL, HIGH_VALUE, NEW_CUSTOMER, SUSPICIOUS, RETURN_ABUSER, CHARGEBACK_ABUSER).

## 5. Golden Demo Adherence
The exact Phase 1 Golden Demo identities have been persisted inside the generated universe to guarantee UI continuity:
- `ORD-82921` / `C-18291`: Legitimate High-Value Smartphone purchase.
- `ORD-10001`: Legitimate normal purchase.
- `ORD-82999` / `C-SUSP` / `RING-001`: Suspicious budget smartphone purchase showing high network linkage.

## 6. Train / Validation / Test Split
The `orders` table includes a `split` column assigning records deterministically:
- **70% TRAIN**
- **15% VALIDATION**
- **15% TEST**

## 7. Deliverables & Persistence
- **SQLite Database:** `database/guardian.db`
- **Raw CSV Exports:** `data/raw/*.csv`
- **Generator Script:** `guardian/data/generator.py`

## 8. Testing Performed
- [x] Reproducibility with `SEED=42`.
- [x] Schema integrity (foreign keys map correctly to customers/products/devices).
- [x] Streamlit UI runs successfully without crashes.
- [x] Phase 1 state management (`st.session_state`) successfully integrates with the schema.

## 9. Known Limitations
- Real courier APIs and payment gateways are completely simulated.
- Database access currently relies on exporting to CSV/SQLite. A future `data_access` module will hook these records directly into the UI tables as the app scales beyond session state limitations.

## 10. Phase 3 Readiness
Guardian is now fully prepared for Phase 3 ML Model development. The `TEST` split is safely isolated for final evaluation, and ground truths are available for precision/recall analysis.

**PHASE 2 STATUS: COMPLETED**
