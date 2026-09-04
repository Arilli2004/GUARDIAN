# GUARDIAN: AI Risk Manager

## What is Guardian?
Guardian is a comprehensive, three-portal AI risk management platform designed for e-commerce. It unifies predictive machine learning, generative AI investigation tools, and synchronized state management to combat fraud, delivery manipulation, return abuse, and friendly fraud chargebacks.

## Problem
Risk teams are slowed down by disconnected tools. Support teams handle disputes without seeing risk scores. Fraud engines decline good customers because they can't see the context. Guardian breaks these silos by establishing **One Order = One Source of Truth**.

## Architecture
- **Customer Portal:** Clean, safe UI for customers to track orders and submit disputes.
- **Merchant Portal:** Operational UI to manage fulfillment, review Guardian AI recommendations, and approve AI response drafts.
- **Analyst Console:** The core intelligence hub featuring the Investigation workspace, Network Radar, Evidence Engine, and LLM Copilot.

## Technology
- **Backend/UI:** Python + Streamlit + SQLite
- **Predictive AI:** Scikit-Learn (Random Forest)
- **Generative AI:** Abstraction layer with deterministic fallback guarantees

## Dataset
Guardian runs on a bespoke 12,000-order synthetic universe with hidden multi-account abuse rings.

## How to Run
```bash
cd guardian
pip install -r requirements.txt
streamlit run app.py
```

## How to Run the Demo
Once the application launches, switch to the **Analyst Portal**, click **Demo Mode**, and select one of the three **Golden Demos**. 

## Limitations
- Prototype uses synthetic data.
- Built-in SQLite graph mapping will scale linearly; production requires Neo4j.

---

## 🏆 Hackathon Submission Instructions (Team Leader)
The project directory has been meticulously cleaned of all intermediate `.md` generation artifacts and development scripts. 

**To submit the project:**
1. Locate the **`GUARDIAN_Hackathon_Submission.zip`** file in this directory. It contains the pristine, frozen source code, models, and startup scripts.
2. Upload this `.zip` file to your hackathon platform (Devpost, Devfolio, etc.).
3. The judges can evaluate the project simply by extracting it and running the included `run_guardian.bat` (Windows) or `run_guardian.sh` (Mac/Linux).
