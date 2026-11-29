# 08. Problem Statement & Opportunity Matrix

## 🎯 Executive Problem Statement

> **"Breltz Bags is experiencing a severe 1,300 bps contribution margin collapse (from ~22% to ~9%) despite 40% YoY topline growth (₹38 Cr) `[TS 00:47, 01:39]`, caused by a ~30% blended return and RTO rate `[TS 02:07]`. This crisis is fueled by an artificial disconnect where performance marketing scales ads that misrepresent product specifications and colors `[TS 09:53, 10:22, 11:20]`, driving high gross conversion on Meta (5.0x reported ROAS) `[TS 04:11]` but generating massive post-purchase returns (75–80% Grade A) `[TS 06:56]`. Because corporate data systems are completely siloed `[TS 08:02]` and return data is never passed back to Meta `[TS 09:12]` or joined to Order IDs `[TS 14:44]`, the company has operated without net-profit visibility, allowing frictionless return policies to subsidize consumer bracketing and operational cash leakage `[TS 11:50, 12:05]`."**

---

## 🏆 Aditya's Non-Negotiable Success OKRs

During the discovery call, CEO Aditya Menon explicitly defined the requirements for a six-month turnaround:
> *"First, I want to know, with numbers, why people are returning. Which product, which channel, which ad, which customer type. I don't want gut feelings in our Monday meeting. Second, I want to act on it. I want customer-initiated returns on the website below 12 percent in two quarters, and contribution margin back to at least 18. And I don't want to do it by just killing growth. If the answer is 'spend less on ads', that's not an answer."* `[TS 15:19]`

```mermaid
graph TD
    subgraph "Target 1: Diagnostic Visibility [TS 15:19]"
        T1["<b>Data Attribution Truth</b><br/>Replace gut feelings with empirical return data by SKU, Channel, Ad Creative, and Customer Cohort."]
    end

    subgraph "Target 2: Operational Reduction [TS 15:19]"
        T2["<b>Website Returns < 12%</b><br/>Slash customer-initiated returns from 21-22% to below 12% within two quarters."]
    end

    subgraph "Target 3: Financial Restoration [TS 15:19]"
        T3["<b>Contribution Margin ≥ 18%</b><br/>Restore CM from 9% to ≥ 18% without artificially choking marketing growth."]
    end

    subgraph "Target 4: Operational Bandwidth [TS 15:51]"
        T4["<b>Warehouse Liberation</b><br/>Free Farhan's logistics team from spending 50% of weekly hours on return triage."]
    end
```

---

## 💡 The Hawky.ai FDE Opportunity Matrix

To bridge from the Root Cause Analysis (RCA) to tangible product and engineering solutions, Hawky.ai can deploy four coordinated intervention pillars:

```mermaid
graph TD
    subgraph "FDE Strategic Intervention Pillars"
        P1["<b>1. Attribution & Net-ROAS Engine</b><br/>Link Order ID + Ad ID + Return Reason + QC Grade<br/>Automate ad pause rules via Marketing API [TS 09:35, 14:44]<br/>Sync serial returner Audience Suppression container"]
        P2["<b>2. PDP Pre-Purchase Sizing Widget</b><br/>Laptop compatibility checker & human-scale visual<br/>Replicate Amazon's 13-14% return benchmark [TS 13:11]"]
        P3["<b>3. Pre-Return Deflection Portal</b><br/>Dynamic questionnaire & compartment video guides<br/>Deflect laptop fit misunderstandings [TS 15:57]"]
        P4["<b>4. Marketplace & Ad Governance</b><br/>Overhaul Myntra catalog (v2 Commuter) [TS 12:41]<br/>Fix ad copy to 15.6-inch [TS 10:22]"]
    end
```

### Strategic Intervention Workstreams

| Workstream | Intervention Area | Core Technical / Operational Action | Expected Business Impact | Target Stakeholder & Transcript Citation |
|---|---|---|---|---|
| **1. Marketing & Attribution** | **Closed-Loop Net-ROAS Engine & Audience Suppression** | Ingest Shopify Order IDs, Warehouse QC Sheets, and Shiprocket data to calculate true **Net ROAS** per ad creative. Execute automated pause rules via Meta Marketing API (`POST /act_{id}/rules`) and sync serial returner hashes into an **Audience Suppression container** `[TS 09:12, 11:50, 14:44]`. For full architecture, see [[11_Assumptions_Debunked_&_Solution_Risks]]. | Immediately stops spend on false-hero ads (Riya UGC); cuts ad spend wasted retargeting serial bracket shoppers. | Sneha (Growth) & Aditya (CEO) `[TS 04:11, 09:35, 15:19]` |
| **2. Pre-Purchase UX** | **Interactive Size & Laptop Matcher** | Embed a visual laptop compatibility widget on PDPs (matching user laptop model e.g. MacBook Pro 16" vs Air 13") with a human-silhouette scale comparison (replicating Amazon's success `[TS 13:11]`). | Prevents sizing surprises before checkout; cuts Commuter returns significantly. | Pooja (CX) & Sneha (Growth) `[TS 06:04, 13:11]` |
| **3. Color Fidelity & PDP** | **True-Color & Natural Light Viewer** | Replace studio-only and warm sunset reel imagery with standardized 360° daylight and indoor office lighting photography; display customer photo carousel on PDP `[TS 11:20, 13:11]`. | Directly eliminates the primary return trigger for Sage Green and Dusty Rose variants `[TS 11:06]`. | Product Team & Sneha `[TS 11:06, 11:20]` |
| **4. Post-Purchase CX** | **Diagnostic Return & Deflection Portal** | Replace Shopify's static 5-option dropdown `[TS 05:14]` with a smart diagnostic return flow. If customer selects "Laptop doesn't fit", display video guide on adjusting inner sleeve before approving label `[TS 15:57 - Pooja]`. | Catches misinformed customers, deflects 15-20% of return requests, and collects structured diagnostic data mapped to Order ID. | Pooja (CX) & Farhan (Ops) `[TS 05:14, 15:57]` |
| **5. Policy & Operations** | **Fair-Use Bracketing Friction** | Introduce soft guardrails for multi-color purchases (e.g., free return on first item, nominal ₹99 restocking fee on returned duplicate variants) `[NOT IN TRANSCRIPT: Policy Recommendation]`. | Drastically curtails speculative bracketing `[TS 11:50]` while maintaining healthy prepaid conversion. | Aditya (CEO) & Farhan (Ops) `[TS 11:50, 12:05]` |
| **6. Marketplace Governance** | **Immediate Myntra Catalog Overhaul** | Overhaul Myntra category tickets to align title (28L), description, and imagery to Commuter v2 specifications `[TS 12:41 - Pooja, 12:54 - Sneha]`. | Immediately lowers Myntra return rate from catastrophic 31% `[TS 02:56]` toward marketplace average. | Farhan (Ops) & Marketplace Lead `[TS 12:41]` |

---

## 🚀 Transition to Prototype Development

With the Root Cause Analysis (RCA) and data triangulation complete, the project is positioned to build a tangible, high-impact prototype demonstrating to Breltz leadership how Hawky.ai's solution will operate in practice.

The working prototype (`prototype/index.html`) establishes three interconnected operational views:
1. **Command Center (`#view-command-center`)**: Solves Workstream 1 with live Net-ROAS telemetry and automated ad pausing.
2. **Breltz Storefront PDP (`#view-storefront`)**: Solves Workstreams 2 & 3 with ambient lighting simulations, interactive laptop sizing, and Amazon-style reviews.
3. **Returns & Exchanges Portal (`#view-return-portal`)**: Solves Workstreams 4 & 5 with 2-tier cascading diagnostics and Same-Trip Doorstep Exchanges (saving ₹320/unit).

For complete technical schemas, API viability, and business economics, see **[[14_Interactive_Prototype_Architecture_&_Tab_Specifications]]**.

---
**Related Links**:
- [[00_Index_MOC]]
- [[01_Company_&_Business_Overview]]
- [[02_Stakeholder_Roles_&_Perspectives]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[04_Channel_&_SKU_Analysis]]
- [[05_Timeline_of_Events]]
- [[06_Systems_&_Data_Silos]]
- [[07_Root_Cause_Analysis_RCA]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
- [[14_Interactive_Prototype_Architecture_&_Tab_Specifications]]
