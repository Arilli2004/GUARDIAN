# GUARDIAN DEMO RUNBOOK

## Startup Instructions
1. Open PowerShell or Terminal.
2. Navigate to `c:\Users\Jagadeesh\Desktop\REC\5th sem\hackthon\rozarpay\GUARDIAN\guardian`.
3. Run `streamlit run app.py`.
4. Open the displayed `localhost` URL in your browser.

## The Presentation Flow
When Guardian launches, begin by showing the **Portal Selector**. Explain:
> "Guardian is an AI Risk Manager protecting the entire transaction lifecycle. Instead of just a dashboard, it provides three synchronized experiences: Customer, Merchant, and Analyst."

### Golden Demo A (Legitimate Customer Safelisting)
**Goal:** Show that Guardian doesn't just block high-value transactions; it protects good customers.
1. Enter Analyst Portal → Navigate to **Demo Mode**.
2. Click `▶️ Run Demo A (Legitimate High-Value)`.
3. Navigate to **Customer Portal** → **My Orders**.
4. Show the clean ₹79,999 order that was instantly approved.
5. Click **Track Order**. Explain that if delivery fails 3 times, Guardian will proactively recommend a refund extension, saving the merchant from an inevitable chargeback.

### Golden Demo B (Abuse Ring Investigation)
**Goal:** Show 94% ML risk detection, network intelligence, and investigation tools.
1. Enter Analyst Portal → Navigate to **Demo Mode**.
2. Click `▶️ Run Demo B (Suspicious Checkout)`.
3. Navigate to **Command Center**. Show the Critical Case in the Risk Queue.
4. Open **Order Investigation**.
5. Highlight the Risk Score and AI Explanation.
6. Click **Open Graph in Radar**. Point out that the device (DEV-00027) connects to multiple fraudulent accounts.

### Golden Demo C (Dispute & AI Grounding)
**Goal:** Show the Evidence Engine and LLM Copilot summarizing a dispute without hallucinations.
1. Enter Analyst Portal → Navigate to **Demo Mode**.
2. Click `▶️ Run Demo C (Customer Dispute)`.
3. Navigate to **Dispute Center**.
4. Show the Customer's unstructured claim ("I never received the package...").
5. Click **Open Investigation**.
6. Show the **Evidence Pack** (Notice proof-of-delivery is MISSING).
7. Click **✨ Draft Response**.
8. Show the LLM drafting a merchant response based *only* on verified facts (offline deterministic fallback).
9. Click **Approve & Send**.
10. Switch to **Merchant Portal** → **Order Management** → Manage. Show that the Merchant can see the draft and definitively resolve the dispute.

## Backup Plan
- **If Graph fails:** The Radar page has a structured text-fallback rendering.
- **If LLM API fails:** Guardian seamlessly defaults to its Phase 4 deterministic generator without crashing.
- **To reset everything:** Go to Demo Mode and click **🔄 Reset Demo State**.

---

## 3-MINUTE PITCH
**0:00 - The Problem:** E-commerce fraud tooling is siloed, causing massive false-positive losses.
**0:30 - The Solution:** Guardian. One Source of Truth, three synced portals.
**0:45 - The Detection:** (Run Demo B). Show 94% AI risk detection in the Analyst Console.
**1:15 - The Network:** Click into Radar to prove the device is linked to an abuse ring.
**1:45 - The Dispute:** (Run Demo C). Show the LLM Grounded Draft Generator parsing the evidence cleanly without hallucination.
**2:30 - The Resolution:** Approve the draft and show it instantly appearing on the Merchant Portal for final sign-off.

## 5-MINUTE PITCH
Run the 3-Minute pitch, but start with **Golden Demo A**.
Prove that Guardian doesn't just block people, it protects legitimate customers buying high-value goods from bad delivery experiences, preventing chargebacks before they happen.
