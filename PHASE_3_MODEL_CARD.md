# GUARDIAN — PHASE 3 MODEL CARDS

## Transaction Fraud (v1)
- **Algorithm:** Random Forest Classifier (balanced)
- **Features:** amount, log_amount, shared_device_count, shared_address_count, shared_payment_count
- **Precision:** 99.00%
- **Recall:** 74.25%
- **ROC-AUC:** 88.03%
- **False Positives:** 2
- **False Negatives:** 69

## Delivery Failure (v1)
- **Algorithm:** Random Forest Classifier (balanced)
- **Features:** amount, log_amount, shared_device_count, shared_address_count, shared_payment_count
- **Precision:** 2.07%
- **Recall:** 23.33%
- **ROC-AUC:** 57.61%
- **False Positives:** 331
- **False Negatives:** 23

## Return Abuse (v1)
- **Algorithm:** Random Forest Classifier (balanced)
- **Features:** amount, log_amount, shared_device_count, shared_address_count, shared_payment_count
- **Precision:** 5.77%
- **Recall:** 86.90%
- **ROC-AUC:** 55.07%
- **False Positives:** 1192
- **False Negatives:** 11

## Chargeback (v1)
- **Algorithm:** Random Forest Classifier (balanced)
- **Features:** amount, log_amount, shared_device_count, shared_address_count, shared_payment_count
- **Precision:** 6.07%
- **Recall:** 73.03%
- **ROC-AUC:** 58.83%
- **False Positives:** 1005
- **False Negatives:** 24

