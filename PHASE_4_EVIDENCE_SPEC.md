# PHASE 4 EVIDENCE SPECIFICATION

## 1. Evidence State Machine
The Guardian Evidence Engine (`guardian/ai/evidence.py`) tracks the exact availability of proof required to contest a dispute or escalate a review. 

Evidence keys:
- `AVAILABLE`: Proof is securely logged.
- `MISSING`: Required proof is missing.
- `NOT_APPLICABLE`: Proof not relevant to the transaction state.

## 2. Evidence Grading System
The Engine computes an overall `readiness_score` (percentage of applicable evidence that is AVAILABLE) and maps it to a Strength Category:
- **STRONG:** 100% readiness.
- **MODERATE:** 50-99% readiness.
- **WEAK:** < 50% readiness.

## 3. Contradiction Engine
A rules-based deterministic engine checks structural mismatches.
- E.g., if a Chargeback is filed for `PRODUCT_NOT_RECEIVED`, but Delivery Events show `DELIVERED` status and Delivery Proof is `AVAILABLE`, the system outputs a Contradiction warning to the Analyst.
