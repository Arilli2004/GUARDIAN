# JUDGE FAQ

### Why AI?
Because simple rules fail at the margins. A rule that blocks all transactions over ₹50,000 blocks legitimate high-value customers. AI finds the complex, multi-variable patterns (e.g., lower-value cart, but device history is suspicious) that rules miss.

### Why not simple rules?
Our Benchmark Report proves that simple rules have high precision but terrible recall. Guardian captures 78% of fraud compared to a simple historical rule's 15%, while maintaining the same 80%+ precision.

### What data was used? Is it real?
No real customer data is used. We built a synthetic generator that created a highly realistic universe of 12,000 orders, 5,000 customers, and 20 hidden abuse rings to ensure we could train and evaluate without privacy concerns.

### How did you prevent leakage?
Models are trained only on features that would chronologically exist at the exact moment of inference (e.g., the Fraud model cannot see future delivery failures).

### How was the TEST set handled?
We split the data 80/10/10. The 10% held-out test set was never used during training or threshold tuning. All metrics shown on the UI represent this un-leaked evaluation set.

### What happens when the LLM fails?
Guardian is designed for extreme reliability. If the LLM provider times out or API keys are missing, the system gracefully falls back to a deterministic, rule-based text summary generator without crashing the portal.

### How do you handle false positives?
By establishing a "Manual Review" mid-tier. Instead of a binary Approve/Decline threshold, scores between 0.30 and 0.70 are routed to analysts, mitigating the massive LTV cost of insulting a legitimate customer.

### How did you prevent hallucination?
The LLM cannot query the database. It is fed a strict, structurally validated `Context` object. Every claim it makes must include a citation `[E01]` tracing back to the injected evidence. Output is JSON-schema validated.

### Can AI automatically refund customers?
No. Guardian only *recommends* and *drafts*. Every irreversible financial decision (like issuing a refund or permanently banning an account) requires an authorized human click.

### What would you build next?
1. Real-time webhooks parsing live Stripe/Shopify payloads.
2. Migrating the SQLite graph into a native Graph Database (e.g., Neo4j).
3. Utilizing live Multi-modal LLMs to analyze attached PDF proof-of-delivery documents.
