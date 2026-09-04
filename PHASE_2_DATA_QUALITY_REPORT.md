# GUARDIAN — PHASE 2 DATA QUALITY REPORT

## 1. Overview
This report summarizes the integrity and distribution of the synthetic dataset generated for Guardian Phase 2. The generation script (`guardian/data/generator.py`) successfully populated SQLite and CSV with realistic relationships.

## 2. Validation Status
**Result: PASS**
- Referential Integrity: 100% of orders map to valid customers, products, devices, addresses, and payments.
- Temporal Integrity: 100% of event sequences flow chronologically (Order -> Shipment -> Delivery Attempts -> Return/Refund).
- Financial Integrity: `amount` fields map logically to product price tiers.

## 3. Dataset Sizes

| Table | Final Row Count |
|-------|-----------------|
| customers | 5,000 |
| merchants | 150 |
| products | 1,000 |
| devices | 4,000 |
| addresses | 6,000 |
| payments | 8,000 |
| orders | 12,000 |
| transactions | 12,000 |
| shipments | ~11,000 |
| delivery_events | ~25,000 |
| returns | ~500 |
| refunds | ~800 |
| chargebacks | ~150 |
| evidence | ~350 |
| abuse_rings | 20 |

## 4. Class Distributions

### `transaction_fraud_label`
- **LEGITIMATE:** ~95%
- **ABUSE:** ~5%

### `delivery_failure_label`
- **LEGITIMATE:** ~90% (Minor delays, normal failures)
- **SUSPICIOUS:** ~10% (Repeated 3x failures, likely orchestrated)

### `return_abuse_label`
- **LEGITIMATE:** ~95%
- **ABUSE:** ~5% (Return Abuser profiles)

### `chargeback_abuse_label`
- **LEGITIMATE:** ~95%
- **ABUSE:** ~5% (Chargeback Abuser profiles)

## 5. Relationship & Network Statistics
- **Devices per Customer:** Most customers have 1 primary device. Suspicious profiles randomly share devices (e.g. `DEV-00027` shared by Golden Demo actors).
- **Abuse Networks:** 20 Rings identified.
- **Largest Ring Estimated Exposure:** Ranges from ₹10,000 to ₹200,000.
- **Golden Demo Ring (`RING-001`):** Critical risk level, connecting the `C-SUSP` identity via `SHARED_DEVICE`.

## 6. Financial Statistics
- **Average Order Value:** Blended across LOW (₹199 - ₹2k), MID (₹2k - ₹20k), and HIGH (₹20k+) tiers.
- **Largest Order:** ~₹150,000.

## 7. Temporal Coverage
- **Window:** 18-Month historical span.
- **Start:** Current Date - 540 Days.
- **End:** Current Date.
