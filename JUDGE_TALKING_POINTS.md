# JUDGE TALKING POINTS

### What problem does Guardian solve?
E-commerce fraud isn't just stolen credit cards anymore. It's organized abuse rings, fake returns, delivery manipulation, and friendly fraud chargebacks. Guardian unifies all these risk vectors into a single, real-time investigation platform.

### What makes it different?
Traditional tools silo risk into "payment" or "customer service". Guardian connects them. Our "One Source of Truth" architecture syncs the Customer, Merchant, and Analyst views so everyone acts on the exact same intelligence simultaneously.

### Where is the AI?
It's a multi-layered approach:
1. **Predictive AI:** Four specialized Random Forest models evaluate Fraud, Delivery, Return, and Chargeback risk dynamically based on historical datasets.
2. **Generative AI:** An LLM abstraction parses unstructured evidence (like disputes) and drafts grounded responses, strictly bounded by the structural evidence engine to prevent hallucinations.

### How are models evaluated?
We generated a massive synthetic dataset with hidden ground-truth labels and split it into Train/Validation/Test sets to ensure honest, out-of-sample precision/recall metrics, which we report natively on the Model Performance page.

### How do you prevent leakage?
Models only use features available chronologically at the time of prediction. For example, the Fraud model during checkout cannot access future "Delivery Failed" events.

### How do you prevent hallucinations?
The LLM operates within a strict Grounding Boundary. It is denied access to raw databases or session state; it only receives validated "Facts" and tagged "Claims", and is validated against an expected JSON schema.

### How is customer privacy handled?
The architecture enforces strict portal isolation. The Customer Portal never exposes network intelligence, risk scores, or connected entities.

### What happens when AI is uncertain?
The system flags the case for "Manual Review" or "Request Evidence". Critical decisions like issuing a refund or declining an order are gated behind Human Approval.

### How does Guardian reduce merchant loss?
By estimating the total Network Financial Exposure—calculating the value of all pending orders linked to the same malicious device or address—Guardian prioritizes cases that actually hurt the bottom line.

### What happens without the LLM?
Guardian is designed for absolute reliability. If the external LLM is offline, the system safely falls back to a deterministic, rule-based summary generator without dropping the session.
