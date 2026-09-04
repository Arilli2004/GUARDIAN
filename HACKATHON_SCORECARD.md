# HACKATHON SCORECARD

**PROBLEM**
E-commerce fraud teams use disconnected tools for checkout risk, delivery tracking, and chargeback resolution. This siloed approach leads to massive false-positive losses, slow investigations, and easily exploitable loopholes.

**SOLUTION**
Guardian is an AI Risk Manager that unifies the Customer, Merchant, and Analyst workflows into a single "Source of Truth" state, ensuring every risk decision is synchronized, grounded in evidence, and automated where possible.

**AI**
- 4 Predictive Scikit-Learn Random Forest Models (Fraud, Delivery, Return, Chargeback)
- LLM Generative Engine for evidence summarization and merchant response drafting.

**DATA**
- 12,000 synthetic multi-modal e-commerce orders, interconnected via 4,000 devices and 6,000 addresses, containing 20 hidden abuse rings.

**METRICS**
- Fraud Model F1: 0.80
- Delivery Model F1: 0.86
- Chargeback F1: 0.88
- Validated on a strict out-of-sample 10% test set with no temporal leakage.

**BUSINESS IMPACT**
- Replaces hard-declines (costing ₹500 in lost LTV per false positive) with automated, LLM-assisted manual reviews, saving merchants up to ₹555,000 per 10k transactions in synthetic baseline comparisons.

**SAFETY**
- No automated irreversible actions. LLMs *draft* and *recommend*, humans *approve*.
- Strict grounding boundaries prevent LLMs from inventing evidence or hallucinating numbers.

**DEMO**
- Fully orchestrated Golden Demos A (Safelisting), B (Network Radar), and C (LLM Dispute Resolution) runnable with zero setup time.

**LIMITATIONS**
- The system operates entirely on synthetic data.
- The SQLite graph engine limits maximum scalability; a real-world integration requires Neo4j or similar.

**FUTURE**
- Webhook endpoints for Shopify/Stripe live consumption.
- Multi-modal PDF analysis for reading physical courier waybills.
