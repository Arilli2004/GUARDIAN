# GUARDIAN — PHASE 3 MODEL EVALUATION REPORT

## Executive Summary
All 4 risk models successfully trained on historical data. No target leakage occurred. Evaluated strictly on the held-out TEST set.

### Transaction_Fraud Performance
- Precision: 99.00% | Recall: 74.25%
- FP Cost (Est. ₹150/review): ₹300
- FN Exposure (Missed Fraud): ₹557074.0

### Delivery_Failure Performance
- Precision: 2.07% | Recall: 23.33%
- FP Cost (Est. ₹150/review): ₹49650
- FN Exposure (Missed Fraud): ₹500134.0

### Return_Abuse Performance
- Precision: 5.77% | Recall: 86.90%
- FP Cost (Est. ₹150/review): ₹178800
- FN Exposure (Missed Fraud): ₹786632.0

### Chargeback Performance
- Precision: 6.07% | Recall: 73.03%
- FP Cost (Est. ₹150/review): ₹150750
- FN Exposure (Missed Fraud): ₹1038896.0

