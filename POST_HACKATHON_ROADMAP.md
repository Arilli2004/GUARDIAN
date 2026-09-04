# GUARDIAN ROADMAP

## CURRENT — IMPLEMENTED (Hackathon Prototype)
- **Three-Portal Architecture:** Synchronized Customer, Merchant, and Analyst views.
- **Predictive AI Engine:** 4 Scikit-Learn Random Forest models evaluating checkout risk, delivery manipulation, return abuse, and chargeback likelihood.
- **Evidence Intelligence:** Deterministic evidence mapping and contradiction detection.
- **LLM Draft Generation:** Safely grounded generative response generation with offline fallbacks.
- **Network Radar:** SQLite-backed relation mapping for devices, addresses, and payment instruments.
- **Audit System:** Immutable event tracking across all UI mutations.

## NEXT — PRODUCTIONIZATION (Post-Hackathon)
- **Live Event Ingestion:** Connect webhooks to consume live Shopify order payloads and Stripe chargeback alerts.
- **Graph Database Migration:** Transition the relational SQLite network mapper to Neo4j or Amazon Neptune to support millisecond traversal across millions of nodes.
- **Multi-modal Document Analysis:** Incorporate vision models to automatically extract text and validity signals from uploaded PDF/JPEG proof-of-delivery receipts.
- **Role-Based Access Control (RBAC):** Implement strict Auth0/SSO identity verification to enforce the human-in-the-loop boundaries securely.
- **Model Retraining Pipelines:** Construct automated drift-detection monitors and scheduled DAGs (e.g. Airflow) to retrain the Random Forest classifiers on new abuse patterns.
