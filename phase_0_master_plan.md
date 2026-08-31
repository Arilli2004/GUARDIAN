# GUARDIAN — PHASE 0 MASTER PLAN

## 1. Executive Product Definition
**Product Name:** GUARDIAN
**Product Category:** AI Risk Manager for Every Transaction
**Tagline:** Detect Risk. Protect Customers. Stop Abuse. Recover Money.
**Core Concept:** Guardian is a defense-only AI-powered transaction risk management platform that monitors an order through its complete lifecycle. It provides live, proactive defense for merchants while ensuring customers are protected from genuine delivery failures or shipping delays.

## 2. Problem Statement
Existing fraud systems are static, reactive, and treat transactions as isolated events. They look at checkout but ignore delivery, returns, and chargebacks. This leads to false positives (blocking good customers) and missed organized abuse (return fraud, fake non-delivery claims). Moreover, legitimate customers suffer when deliveries fail, and merchants lack automated intelligence to manage this lifecycle seamlessly.

## 3. Target Users
1. **The Merchant / Risk Investigator:** E-commerce operators, fraud analysts, and customer support leads who need real-time, explainable visibility into transaction risk and automated decision-making.
2. **The E-Commerce Customer (Simulated):** Everyday shoppers who expect a seamless checkout, fair evaluation, proactive delivery protection, and quick resolutions when things go wrong.

## 4. Product Principles
- **Live Experience:** The system reacts to real-time events rather than displaying static data.
- **Order-Centric:** The Order ID is the gravitational center connecting the customer, payment, shipment, and disputes.
- **Explainable AI:** Never just a score. Every risk assessment (e.g., "94%") is accompanied by a SHAP-like breakdown ("Why?").
- **Balanced Protection:** We protect merchants from fraud and customers from poor delivery experiences.
- **Grounded Evidence:** AI must strictly adhere to database facts. No hallucinations in dispute resolution.
- **Defense-Only:** Guardian does not attack; it identifies, recommends, blocks, or holds based on configured merchant policies.

## 5. Complete Transaction Lifecycle
```text
CUSTOMER → PLACES ORDER
   ↓
ORDER → PAYMENT CONFIRMED
   ↓
REAL-TIME RISK ANALYSIS (GUARDIAN AI)
   ↓
DECISION (APPROVE / VERIFY / REVIEW / HOLD)
   ↓
SHIPMENT CREATED
   ↓
DELIVERY MONITORING (GUARDIAN TRACKING)
   ↓
DELIVERY EVENTS (ATTEMPTS / FAILURES)
   ↓
DECISION (RETRY / EXTEND / REFUND)
   ↓
RETURN REQUEST
   ↓
RETURN RISK ANALYSIS
   ↓
CHARGEBACK / DISPUTE INITIATED
   ↓
EVIDENCE ANALYSIS
   ↓
DEFEND / REVIEW (LLM GROUNDED)
   ↓
GROUNDED EVIDENCE PACKET (PDF)
```

## 6. System Architecture
**Core Flow:**
1. **Customer Simulator** generates transactional and lifecycle events.
2. **Event Layer** ingests these events in real-time.
3. **Database** (SQLite) stores entities (Orders, Customers, Events).
4. **AI/ML Engines** calculate Transaction, Delivery, Return, and Network Risk.
5. **Decision & Policy Engine** applies merchant rules to AI outputs.
6. **UI State** updates the live interface immediately.

## 7. Information Architecture
Guardian’s structure is flat, enabling operators to reach any critical function within 1-2 clicks. The primary axis is the **Command Center** (macro view), leading into **Live Transactions** (micro view), and specialized modules (Delivery, Radar, Evidence).

## 8. Navigation Structure
```text
GUARDIAN
├── 📊 Command Center (Overview & KPIs)
├── ⚡ Live Transactions (Real-time feed & table)
├── 🚚 Delivery (Shipment tracking & protection)
├── 🕸️ Guardian Radar (Network analysis & abuse rings)
├── ↩️ Returns (Return risk queue)
├── ⚠️ Chargebacks (Dispute management)
├── 📄 Evidence Center (Grounded packet generation)
├── 📈 Model Performance (AI metrics & ROI)
├── ⚙️ Policies (Merchant configuration)
└── 🎮 Demo Mode (Hackathon event injector)
```

## 9. Complete Screen Inventory
1. Customer Product Page
2. Customer Checkout
3. Customer Order Status
4. Command Center
5. Live Transactions (List)
6. Order Investigation (Detail View)
7. Delivery Monitor (List)
8. Guardian Radar (Graph View)
9. Returns (Queue)
10. Chargebacks (Queue)
11. Evidence Center (Detail & Generator)
12. Model Performance
13. Policies Configuration
14. Demo Mode Control Panel

*Note: Delivery Detail, Return Investigation, and Evidence Detail are integrated into the **Order Investigation** screen via sub-tabs to prevent navigation fatigue (Rule 13).*

## 10. Detailed Screen Specifications
### Command Center
- **Purpose:** Macro view of system health and active risks.
- **Components:** KPI Banner (Protected ₹, Active Orders, Delivery Issues), Live Feed sidebar, High-Risk Orders table snapshot, Exposure Chart.
- **Real-Time:** Updates as Demo Mode injects events.

### Order Investigation (The Hub)
- **Purpose:** The single source of truth for an Order.
- **Components:**
  - **Header:** Order ID, Amount, Customer, Current Status, Primary CTA (Action Center).
  - **Risk Summary:** AI Score + "Why Guardian Flagged This" (Feature importance).
  - **Tabs:** Order Timeline, Delivery Monitor, Network (Mini-Radar), Returns/Chargebacks, Evidence.

### Guardian Radar
- **Purpose:** Visualize entity relationships to find abuse rings.
- **Components:** Interactive PyVis/NetworkX graph. Nodes = Customers, Devices, Addresses. Edges = Transactions. Click node -> Details Sidebar.

### Evidence Center
- **Purpose:** Generate chargeback defense PDFs.
- **Components:** Reason Code, Missing vs Available Evidence Checklist, Grounded Generation Log (Stepper), PDF Preview.

## 11. Customer Simulator Journey
**Browse** (Views Product) → **Buy** (Fills Checkout) → **Order Created** (Success UI) → **Shipment** (Tracking UI) → **Delay/Fail** (Delivery Updates) → **Refund** (Guardian protects customer).
*UX:* Simple, distinct from the merchant dashboard (light mode vs dark mode).

## 12. Merchant Journey
**Login** → **Command Center** (Sees Protected ₹ and Live Feed) → **New Transaction** flashes in feed → Clicks to **Order Investigation** → Views **Risk Analysis (SHAP)** → Rejects/Approves based on **Action Center** recommendations.

## 13. Investigator Journey
**Open Suspicious Case** → Reads **Why? (Risk Explanation)** → Opens **Guardian Radar** → Sees **Connected Entities** (e.g., 1 Device, 5 Accounts) → Calculates **Exposure** → Makes **Decision** (Hold/Block) → Generates **Evidence** if disputed.

## 14. Real-Time Event Architecture
Events dictate state.
- `ORDER_CREATED`: Ingest order, trigger `RISK_ANALYSIS_STARTED`.
- `RISK_ANALYSIS_COMPLETED`: Update DB, push to UI, update KPIs.
- `DELIVERY_FAILED`: Increment attempt counter, trigger Policy Engine -> recommend `RETRY` or `EXTEND`.
- `CHARGEBACK_CREATED`: Trigger Evidence Engine, update Protected ₹ (at risk).

## 15. Database/Data Model (SQLite)
- `customers` (id, name, history_score)
- `transactions` (id, order_id, amount, payment_method)
- `orders` (id, customer_id, status, risk_score)
- `devices` / `addresses` (id, risk_flags)
- `shipments` (id, order_id, attempts, status)
- `chargebacks` (id, order_id, reason_code, status)
- `audit_events` (id, timestamp, event_type, message, severity)

## 16. AI/ML Architecture
- **Features:** Pandas-based feature engineering (velocity, reuse, historical abuse).
- **Core Model:** XGBoost Classifier for Fraud Risk.
- **Explainability:** SHAP values map to human-readable reasons.
- **Network Graph:** NetworkX computes centrality and connected components.
- **Generative:** LLM strictly prompted with JSON facts to output a defense narrative.

## 17. Transaction Risk Engine
- **Inputs:** Order Value, Customer History, Device Hash, Address Hash, Time of Day.
- **Outputs:** Score (0-100%).
- **Thresholds:** < 30% (Approve), 30-70% (Verify), > 70% (Review), > 90% (Hold).

## 18. Delivery Risk Engine
- **Inputs:** `DELIVERY_ATTEMPTED` events, Current Time vs Expected Time.
- **Outputs:** State changes (Transit -> Delayed -> Failed).
- **Logic:** Tracks attempt counts against merchant policy thresholds.

## 19. Return Risk Engine
- **Inputs:** Customer Return Rate, Product Category, Previous Chargebacks.
- **Outputs:** Return Risk Score. Recommendations: Auto-Accept, Require Photos, Manual Review.

## 20. Guardian Radar / Network Engine
- **Concept:** Bipartite graph mapping Users to Entities (Device, Address).
- **Risk Propagation:** If Device A is linked to Fraudulent Customer 1, Customer 2 using Device A inherits "Shared Device Risk".
- **Visuals:** Node color indicates risk, size indicates transaction volume.

## 21. Decision Engine
The arbiter between ML and Policies.
- *Conflict Resolution:* If Transaction Risk is LOW but Delivery fails 3 times -> Prioritize Customer Protection -> REFUND.
- If Transaction Risk is HIGH and Delivery is Normal -> Prioritize Merchant Protection -> HOLD/VERIFY.

## 22. Policy Engine
Configurable thresholds in the `Policies` UI:
- `MAX_DELIVERY_ATTEMPTS` (default: 3)
- `MAX_EXTENSION_HOURS` (default: 48)
- `AUTO_REFUND_ENABLED` (Boolean)
- `MANUAL_REVIEW_THRESHOLD` (Value in ₹)

## 23. Money / Protected ₹ Engine
**KPI Formulas:**
- `Protected ₹` = (Fraud Value Blocked) + (Refunds via Delivery Protection) + (Chargebacks Won)
- `Potential Exposure` = Value of active orders currently flagged as HIGH risk.
- `Recoverable ₹` = Value of open chargebacks with >80% Evidence Completeness.

## 24. Chargeback Engine
Tracks dispute lifecycle. Maps standard Reason Codes (e.g., "Product Not Received", "Fraudulent") to required evidence checklists (Tracking Number, IP Address, Delivery Proof).

## 25. Evidence Engine
- **Flow:** Receives Dispute -> Queries `orders`, `shipments`, `audit_events` -> Checks off required list.
- **Grounded AI:** Injects *only* found facts into LLM prompt. Missing data explicitly labeled `EVIDENCE GAP`.
- **Output:** Professional, unemotional narrative defending the merchant.

## 26. PDF Architecture
Uses `ReportLab` or similar to generate a structured document.
**Layout:**
1. Guardian Header + Case ID
2. Executive Summary & AI Narrative
3. Timeline of Events (from `audit_events`)
4. Customer & Network Connections
5. Evidence Checklist & Gaps

## 27. Model Metrics Architecture
- Analyzes held-out test data.
- **Display:** Precision, Recall, F1, False Positive Rate.
- **Business Impact:** Calculates "Missed Fraud Cost" vs "False Positive Cost" to prove Guardian saves more money than simple rules.

## 28. Live Feed Architecture
- Polling/State management in Streamlit fetching the latest 20 `audit_events`.
- Visual queues: 🟢 (Success/Low Risk), 🟡 (Warning/Action Needed), 🔴 (Critical/High Risk), ⚡ (System Event).
- Clicking an event routes to the associated Order ID.

## 29. Demo Mode Architecture
A hidden or sidebar panel exclusively for the hackathon presentation.
**Buttons map to backend Event injections:**
- `[ Inject Normal Order ]`
- `[ Inject Fraud Network Order ]`
- `[ Fail Delivery Attempt 1 ]`
- `[ Trigger Chargeback ]`
Updates database immediately, triggering the UI to react live.

## 30. Visual Design System
- **Theme:** Professional Fintech Dark Mode (feels like a control center).
- **Colors:**
  - Background: #121212
  - Surface: #1E1E1E
  - Primary: #3B82F6 (Blue)
  - Low Risk: #10B981 (Green)
  - Medium Risk: #F59E0B (Yellow)
  - Critical: #EF4444 (Red)
- **Typography:** Sans-serif (Inter/Roboto), monospace for IDs and Timestamps.

## 31. Component Library
- **Stat Cards:** Value + Delta + Sparkline.
- **Severity Badges:** Pill-shaped, color-coded text.
- **Timeline:** Vertical connected dots for order history.
- **Action Center:** Emphasized panel with Primary and Secondary CTAs.

## 32. Loading / Error / Empty States
- **Loading:** Meaningful progress texts ("Analyzing device network...") instead of spinners.
- **Errors:** Graceful degradation. "Risk Engine unavailable. Applying default fallback policy."
- **Empty:** "No active delivery issues. All shipments on track."

## 33. Accessibility
- High contrast for risk colors.
- Clear icon + text pairings (never rely on color alone).
- Prominent and unambiguous CTA buttons.

## 34. Security / Defense-Only Boundary
- Guardian cannot block a user’s bank account or initiate punitive actions outside the merchant's domain.
- Terminology strictly avoids "Fraudster" in favor of "High-Risk Behavior" or "Coordinated Activity."
- Automation limits bound by merchant policies.

## 35. Technical Architecture
**Stack:** Python, Streamlit (Frontend/UI), SQLite (Database), Pandas/Scikit-Learn/XGBoost (ML), PyVis (Network Graph), OpenAI API (Narrative Generation).
- **Why:** Optimizes for rapid development, extreme reliability during live demos, and minimal infrastructure overhead. Avoids K8s/Kafka complexity.

## 36. Folder Structure
```text
/guardian
├── /app                  # Streamlit UI & Pages
├── /core                 # Event Engine, Decision Engine, Policies
├── /models               # ML Models, Feature Engineering
├── /data                 # SQLite DB, Synthetic Datasets
├── /utils                # PDF Generator, LLM Prompts
└── /demo                 # Demo Mode Event Injectors
```

## 37. Implementation Phase Roadmap
1. **PHASE 0:** Design Lock (Complete)
2. **PHASE 1:** UI Foundation & Database Schema
3. **PHASE 2:** Synthetic Data Generation
4. **PHASE 3:** Live Event & Order Simulator (Demo Mode foundation)
5. **PHASE 4:** Transaction Risk AI Integration
6. **PHASE 5:** Delivery Risk + Policy Engine
7. **PHASE 6:** Guardian Radar (Graph DB/PyVis)
8. **PHASE 7:** Money / Protected ₹ Calculations
9. **PHASE 8:** Return & Chargeback Workflows
10. **PHASE 9:** Evidence Engine & PDF Generation
11. **PHASE 10:** Model Metrics Dashboard
12. **PHASE 11:** Full System Integration
13. **PHASE 12:** Demo Mode Polish
14. **PHASE 13:** UI / UX Polish
15. **PHASE 14:** Testing & Rehearsal

## 38. Acceptance Criteria
- [x] Exact product positioning defined.
- [x] Core problem and target users mapped.
- [x] Complete transaction lifecycle mapped.
- [x] Navigation and Screen Inventory locked.
- [x] Database, Event, ML, and Network architectures defined.
- [x] Decision, Delivery, and Evidence engines specified.
- [x] Money KPIs formulas defined.
- [x] Visual system and Demo Mode planned.

## 39. Golden Demo Script
**Scenario A (Customer Protection):**
- Inject ₹79,999 order. Risk is LOW. Approved.
- Inject `DELIVERY_FAILED` #1 -> UI shows Retry.
- Inject `DELIVERY_FAILED` #2 -> UI shows Package Moving -> Extends Window.
- Inject `DELIVERY_FAILED` #3 -> Policy threshold hit -> UI auto-recommends REFUND to protect customer.

**Scenario B (Merchant Protection):**
- Inject ₹24,999 order. Risk hits 94% (CRITICAL).
- Review -> Open Guardian Radar -> Reveal 1 device shared by 6 accounts.
- Show Exposure (₹1,50,000 at risk).
- Inject Dispute -> Trigger Evidence Engine -> Generate Grounded PDF proving device reuse and past delivery confirmations.

## 40. Final Product Architecture Diagram

```mermaid
graph TD
    CS[Customer Simulator] -->|Events| EL[Event Layer]
    DM[Demo Mode Panel] -->|Injects Events| EL
    
    EL --> DB[(SQLite Database)]
    
    DB --> FE[Feature Engine]
    FE --> TR[Transaction Risk Model]
    FE --> RR[Return Risk Model]
    DB --> NE[Network Engine / Radar]
    DB --> DE[Delivery Engine]
    
    TR --> DCE[Decision & Policy Engine]
    RR --> DCE
    NE --> DCE
    DE --> DCE
    
    DCE --> UI[UI State / Streamlit]
    
    UI --> CC[Command Center]
    UI --> LT[Live Transactions]
    UI --> OI[Order Investigation]
    UI --> EE[Evidence Engine]
    
    EE -->|LLM + Facts| PDF[Grounded PDF]
```
