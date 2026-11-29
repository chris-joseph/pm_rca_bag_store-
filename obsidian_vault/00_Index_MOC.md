---
custom-width: 1920px
---
# 00. Map of Content (MOC) & Executive Dashboard

Welcome to the **Breltz Bags Root Cause Analysis & Diagnostic Knowledge Vault**. This knowledge base systematically deconstructs the business performance, unit economics, stakeholder hypotheses, and operational data from the discovery call between Breltz Bags and Hawky.ai.

Every fact, metric, and quote in this vault is strictly anchored to transcript timestamps (`[TS MM:SS]`). Any analytical extrapolation, derived benchmark, or simulation is explicitly tagged as `[NOT IN TRANSCRIPT: <context>]`.

---

## 🧭 Vault Navigation & Knowledge Graph

The vault is organized into modular notes connected via bi-directional Obsidian wikilinks. Below is the architectural relationship between each domain:

```mermaid
flowchart TD
    MOC["00_Index_MOC"] --> BIZ["01_Company_&_Business_Overview"]
    MOC --> STAKE["02_Stakeholder_Roles_&_Perspectives"]
    MOC --> FIN["03_Financial_&_Unit_Economics_Breakdown"]
    MOC --> SKU["04_Channel_&_SKU_Analysis"]
    MOC --> TIME["05_Timeline_of_Events"]
    MOC --> SYS["06_Systems_&_Data_Silos"]
    MOC --> RCA["07_Root_Cause_Analysis_RCA"]
    MOC --> PROB["08_Problem_Statement_&_Opportunity_Matrix"]
    MOC --> METRICS["09_Metrics_Dictionary_&_Formulas"]
    MOC --> EVIDENCE["10_Transcript_Evidence_&_Quotes_Index"]
    MOC --> RISKS["11_Assumptions_Debunked_&_Solution_Risks"]
    MOC --> PIPE["12_FDE_Data_Pipeline_&_Attribution_Stitching"]
    MOC --> SOL["13_Solution_Architecture_&_Counter_Arguments"]
    MOC --> PROTO["14_Interactive_Prototype_Architecture_&_Tab_Specifications"]

    BIZ <--> FIN
    BIZ <--> SKU
    STAKE <--> RCA
    SKU <--> FIN
    TIME <--> RCA
    SYS <--> FIN
    SYS <--> RCA
    FIN --> RCA
    SKU --> RCA
    RCA --> PROB
    METRICS <--> FIN
    EVIDENCE <--> STAKE
    RISKS <--> RCA
    RISKS <--> PROB
    PIPE <--> SYS
    PIPE <--> SOL
    SOL <--> PROB
    SOL <--> PROTO
    PIPE <--> PROTO
```

---

## 📊 Executive KPI Scorecard

The core paradox: **Topline growth is accelerating (+40% YoY), but unit profitability has collapsed.**

| Metric | Baseline / Historical | Current Reality | Variance / Business Impact | Target (Next 2 Quarters) | Evidence / Transcript Indicator | Linked Vault Note |
|---|---|---|---|---|---|---|
| **Annual Revenue** | ~₹27.1 Cr `[NOT IN TRANSCRIPT: Derived]` | **₹38 Cr** | +40% YoY growth | Continued growth | `[TS 00:47, 01:39 - Aditya]` | [[01_Company_&_Business_Overview]] |
| **Contribution Margin** | **~22%** (2 yrs ago) | **~9%** | **-1,300 bps** (Margin crisis) | **≥ 18%** | `[TS 01:39, 15:19 - Aditya]` | [[03_Financial_&_Unit_Economics_Breakdown]] |
| **Blended Return / RTO Rate** | ~15-18% `[NOT IN TRANSCRIPT: Estimate]` | **~30%** | ~₹11.4 Cr gross GMV returned | Total return reduction | `[TS 02:07 - Aditya, 02:15 - Farhan]` | [[04_Channel_&_SKU_Analysis]] |
| **Website Customer Returns** | Industry avg ~12% `[NOT IN TRANSCRIPT]` | **21% - 22%** | Direct reverse shipping & handling bleed | **< 12%** | `[TS 02:56 - Farhan, 15:19 - Aditya]` | [[04_Channel_&_SKU_Analysis]] |
| **Myntra Return Rate** | ~20% `[NOT IN TRANSCRIPT: Benchmark]` | **31%** | Outdated catalog (Commuter 30 listing) | Align to catalog v2 | `[TS 02:56 - Farhan, 12:41 - Pooja]` | [[04_Channel_&_SKU_Analysis]] |
| **Amazon Return Rate** | Benchmark | **13% - 14%** | Healthy control group (2,400 reviews + visuals) | Maintain | `[TS 02:56 - Farhan, 13:11 - Sneha]` | [[04_Channel_&_SKU_Analysis]] |
| **Monthly Ad Spend** | ~₹25L `[NOT IN TRANSCRIPT: Estimate]` | **₹45L - ₹48L** | Scaled aggressively on false ROAS signals | Net-ROAS optimization | `[TS 03:12 - Sneha]` | [[03_Financial_&_Unit_Economics_Breakdown]] |
| **Warehouse Grade A Returns** | N/A | **75% - 80%** | Proves product is not defective; expectation mismatch | Salvage recovery | `[TS 06:56 - Farhan]` | [[02_Stakeholder_Roles_&_Perspectives]] |

---

## 🗂️ Master Index of Vault Notes

1. **[[01_Company_&_Business_Overview]]**
   - Brand genesis, D2C origins, omnichannel expansion (Amazon, Myntra, Corporate).
   - Product catalog: Commuter 28L v2, Commuter 30, Voyager 40L, School Bags.
   - Channel sales and revenue distribution matrix.

2. **[[02_Stakeholder_Roles_&_Perspectives]]**
   - Stakeholder profiles: Aditya Menon (CEO), Sneha Kulkarni (Growth), Farhan Qureshi (Ops), Pooja Iyer (CX), Karan Bhatia & Meera Nair (Hawky).
   - Conflict matrix: Mental models, stated hypotheses vs. factual data truth.

3. **[[03_Financial_&_Unit_Economics_Breakdown]]**
   - Margin compression waterfall (22% → 9%).
   - Hidden return costs: Forward freight loss, reverse logistics (₹140–180), QC/repackaging, 12% Grade B salvage markdown at 40% off, inventory lock-up (8–10 days).
   - The ROAS illusion: Reported Meta ROAS (5.0x) vs. Net-Realized ROAS (1.8x).

4. **[[04_Channel_&_SKU_Analysis]]**
   - Channel comparison: Why Amazon outperforms Website by 800 bps and Myntra by 1,700 bps.
   - Hero SKU spotlight: Commuter 28L (30% website revenue, highest returns).
   - Colorway mismatch: Sage Green ("looks grey") & Dusty Rose ("looks brown").
   - Customer behavioral patterns: COD refusal vs. Free-return "bracketing".

5. **[[05_Timeline_of_Events]]**
   - Chronological map from 2019 founding through Diwali policy shifts, February Commuter v2 launch, March ad copy changes, and April UGC scale.
   - Cause-and-effect timeline diagram illustrating the origin of the margin leak.

6. **[[06_Systems_&_Data_Silos]]**
   - Technical architecture audit: Shopify, Unicommerce, Shiprocket, Freshdesk, Meta Ads Manager, Seller Central.
   - Data gap analysis: Lost attribution (40% tagged), lack of Meta CAPI refund signals, disconnect between customer support voice and return processing.

7. **[[07_Root_Cause_Analysis_RCA]]**
   - Ishikawa (Fishbone) diagram across 5 operational dimensions.
   - 5-Whys systematic interrogation.
   - The 4 fundamental systemic root causes: Expectation Distortion, Misaligned Growth Incentives, Zero-Friction Bracketing, and Data Silos.

8. **[[08_Problem_Statement_&_Opportunity_Matrix]]**
   - Executive synthesis of the core problem.
   - Aditya's 3 non-negotiable success criteria.
   - High-impact FDE intervention opportunities (attribution pipeline, net-ROAS engine, pre-purchase sizing widget, pre-return deflection).

9. **[[09_Metrics_Dictionary_&_Formulas]]**
   - Master reference dictionary of 16 business and product metrics.
   - Formal definitions, algebraic formulas, Breltz worked calculations, and transcript citations.

10. **[[10_Transcript_Evidence_&_Quotes_Index]]**
    - Chronological table of 35+ transcript evidence points from `[TS 00:47]` to `[TS 16:52]`.
    - Verbatim quotes, speakers, issues, concrete data points, and direct links to analysis notes.

11. **[[11_Assumptions_Debunked_&_Solution_Risks]]**
    - In-depth audit of 7 leadership problem assumptions vs ground truth data.
    - Technical deconstruction of 8 naive solution traps (CAPI auto-optimization fallacy, PDF guides, WhatsApp surveys).
    - Architecture of Meta Audience Suppression (container vs user hashes) and Marketing API automation rules.

12. **[[12_FDE_Data_Pipeline_&_Attribution_Stitching]]**
    - Technical specification of the End-to-End Transaction Pipeline (Ad Click -> Order -> ERP -> Courier -> Return -> QC).
    - The 4-Tier Identity Stitching Waterfall recovering 60% attribution loss to achieve >85% deterministic coverage.
    - Master ID & Tag Reference Dictionary (16 identifiers with source, format, purpose, failure consequence, and fallback path).
    - Amazon-Style Genuine User Reviews & Incentivization Engine via automated WhatsApp post-delivery loop.
    - Separation of Enterprise Production Architecture vs Pragmatic Prototype Scope.

13. **[[13_Solution_Architecture_&_Counter_Arguments]]**
    - Comprehensive strategic roadmap covering the 4 core solution pillars.
    - Detailed evaluation matrix of proposals, transcript-backed counter-arguments, e-commerce reality risks, and FDE mitigations.

14. **[[14_Interactive_Prototype_Architecture_&_Tab_Specifications]]**
    - Deep 5-dimensional specifications across all 3 interactive prototype tabs (`prototype/index.html`).
    - Tab 1: Hawky Command Center (Light BI Analytics, GA4 scorecards, Mixpanel retention funnel, Tableau Net-ROAS matrix, single-order investigation dossier `#BRET-8921`, live API webhooks).
    - Tab 2: Breltz.com Storefront PDP (Bellroy-grade, 5500K/4000K/3000K ambient light switcher, interactive laptop fit finder, model height scale visualizer, verified review gallery).
    - Tab 3: Returns & Exchanges Resolution Portal (Loop Returns standard, 5-cluster 2-tier cascading taxonomy, Same-Trip Doorstep Exchange saving ₹320/unit, zero store credit).
    - Master specifications matrix and transcript problem-solution alignment.
