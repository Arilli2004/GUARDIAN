# FINAL 5-MINUTE DEMO SCRIPT

**0:00–0:40 — Problem & Architecture**
"E-commerce merchants lose millions because risk systems are siloed. Chargebacks happen because support teams don't see fraud scores. Guardian is an AI Risk Manager that connects transaction risk, delivery risk, return abuse, chargebacks, and related accounts into one investigation workflow. We use a three-portal architecture—Customer, Merchant, Analyst—all sharing one source of truth."

**0:40–1:40 — Golden Demo A (Legitimate Protection)**
*(Run Demo A)*
"But Guardian doesn't just block people. It protects legitimate customers. Here's a ₹79k phone order. It's approved instantly. But wait—the courier fails to deliver it twice. Instead of waiting for a furious customer to file a chargeback, Guardian dynamically detects the delivery risk anomaly and recommends the merchant extend the refund window proactively."

**1:40–2:30 — Golden Demo B (Abuse Network)**
*(Run Demo B)*
"Now let's look at a bad actor. A suspicious transaction scores 94% fraud risk. The merchant is alerted, and the Analyst opens the case. We use Guardian Radar to visualize the network. The device used for this order connects to six other accounts with previous chargebacks. We've instantly mapped the abuse ring."

**2:30–3:40 — Golden Demo C (Dispute Intelligence)**
*(Run Demo C)*
"The customer fights back and submits an unstructured dispute. Guardian's Evidence Engine isolates the claim and maps it against the delivery logs. Using an LLM bound by a strict factual grounding framework, Guardian detects the contradiction and drafts a merchant response without any hallucinations."

**3:40–4:20 — Human Approval & Resolution**
*(Click Approve and switch to Merchant Portal)*
"Guardian recommends; humans decide. The Analyst approves the draft. Over in the Merchant Portal, the merchant reviews the AI's work and signs off on the resolution, which updates the Customer Portal instantaneously. One order, one source of truth."

**4:20–5:00 — Metrics, Impact & Close**
*(Show Model Performance Page)*
"Because this is built on a massive 12,000-order synthetic dataset, our models are rigorously evaluated on a held-out test set, hitting an 88% F1 Score on Chargebacks. We estimate this saves ₹555k per 10k transactions compared to standard baseline rules. Guardian doesn't replace the risk team. It gives them the intelligence to act faster and with better evidence."
