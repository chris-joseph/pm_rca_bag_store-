---
custom-width: 100
---
# 03. Financial & Unit Economics Breakdown

## 📉 The Contribution Margin Collapse

Two years ago, Breltz Bags operated with a healthy **~22% Contribution Margin (CM)** `[TS 01:39 - Aditya]`. Today, despite expanding topline revenue to **₹38 Crore (+40% YoY)** `[TS 00:47, 01:39 - Aditya]`, contribution margin has collapsed to **~9%** `[TS 01:39 - Aditya]`. This represents an erosion of **1,300 basis points (bps)**, placing the business in financial jeopardy.

```mermaid
graph TD
    subgraph "Gross vs Net Realization"
        A["Gross Revenue: ₹38.0 Cr [TS 00:47]"] --> B["Gross Margin (~55%): ₹20.9 Cr [NOT IN TRANSCRIPT: Estimated]"]
        B --> C["Historical CM (22%): ₹8.36 Cr [TS 01:39]"]
        B --> D["Current CM (9%): ₹3.42 Cr [TS 01:39]"]
        C -->|Unaccounted Leakage: -₹4.94 Cr / yr| D
    end
    style D fill:#ffcccc,stroke:#ff0000,stroke-width:2px
    style C fill:#ccffcc,stroke:#00aa00,stroke-width:2px
```

---

## 💸 Anatomy of a Return: The Compounding Cost Waterfall

Every return represents a compounding financial drain. As Aditya Menon noted:
> *"We're losing a lot of sales to returns, and every return also costs us money on top. Reverse pickup, QC, repacking, some of it we can't resell. It's like we pay twice."* `[TS 01:39]`

### Cost Elements per Returned Order (Commuter 28L Illustrative Model)

| Cost Component | Unit Cost / Value Impact | Transcript Status | Operational Reality & Citation |
|---|---|---|---|
| **Forward Freight** | ₹90 – ₹120 | `[NOT IN TRANSCRIPT: Estimated standard 3PL D2C surface rate]` | Incurred upon initial shipment via Shiprocket. Non-recoverable `[TS 02:32 - Farhan]`. |
| **Reverse Logistics** | **₹140 – ₹180** | **Verbatim Transcript Fact** | Billed by 3PL courier based on destination pincode and weight `[TS 07:27 - Farhan]`. |
| **Warehouse QC & Inspection** | ₹25 – ₹35 | `[NOT IN TRANSCRIPT: Estimated labor cost]` | Farhan's team grades each return into A, B, or C `[TS 06:56]`. Spends 50% of weekly warehouse bandwidth `[TS 15:51]`. |
| **Repackaging & Consumables** | ₹20 – ₹30 | `[NOT IN TRANSCRIPT: Estimated materials cost]` | Fresh polybags, silica packs, barcode stickers, and replacement hangtags `[TS 07:27 - Farhan]`. |
| **Salvage Write-Down (Grade B/C)** | **~₹120 – ₹150** (Blended) | **Verbatim Transcript Fact** (Rate & Discount) | **12% of returns cannot be sold as new**, relegated to "seconds sales" at **40% discount** `[TS 07:27 - Farhan]`. |
| **Stockout Opportunity Cost** | Unquantified (High) | **Verbatim Transcript Fact** | Reverse transit takes **8 – 10 days** `[TS 07:27]`. **300 hero SKUs were stranded in transit** while the website was stocked out `[TS 07:27]`. |
| **Total Cash & Depreciation Bleed** | **~₹395 – ₹515 per return** | `[NOT IN TRANSCRIPT: Calculated Unit Loss]` | **Every customer return erases the contribution margin of 2–3 retained orders.** |

```mermaid
flowchart LR
    FWD["Forward Shipping<br/>(₹100 sunk) [NOT IN TRANSCRIPT]"] --> REV["Reverse Courier<br/>(₹140-180 cash) [TS 07:27]"]
    REV --> QC["QC & Repacking<br/>(₹50 labor/poly) [NOT IN TRANSCRIPT]"]
    QC --> SALV["12% Salvage @ 40% Off<br/>(₹130 markdown) [TS 07:27]"]
    SALV --> LOCK["8-10 Days Stock Lockup<br/>(300 units stranded) [TS 07:27]"]
    LOCK --> BLEED["Net Loss per Return:<br/><b>₹440+ (18% of AOV)</b>"]
    style BLEED fill:#ff9999,stroke:#cc0000,stroke-width:2px
```

---

## 📣 Marketing Spend Breakdown & The "ROAS Illusion"

Breltz spends **₹45 to ₹48 Lakhs per month** (~₹5.5 Crore annually) on digital customer acquisition `[TS 03:12 - Sneha]`:

```mermaid
pie title Monthly Ad Spend Split (₹48 Lakhs Total) [TS 03:12]
    "Meta Ads (Advantage+ & UGC)" : 28
    "Google Ads (Search & PMax)" : 9.5
    "Amazon Sponsored Ads" : 6
    "Influencer Barter & Fees" : 4.5
```

### The Mechanism of the "ROAS Illusion"

Sneha (Head of Growth) scales campaigns based on Meta’s reported Return on Ad Spend (ROAS) `[TS 04:11]`:
- **Scale Threshold**: Meta ROAS > 3.0x `[TS 04:11]`
- **Kill Threshold**: Meta ROAS < 1.8x (for 1 week) `[TS 04:11]`
- **Top Performer**: Commuter 28L UGC ads (Riya video) delivering **4.5x – 5.0x reported ROAS** `[TS 04:11]`.

> [!CAUTION]
> **The Critical Architectural Defect & The CAPI Fallacy**: Meta Ads Manager and CAPI **only receive the initial `Purchase` event** `[TS 09:12 - Sneha]`. Meta’s Conversions API rejects negative values, treats `Refund` as an unmonitored custom event, and **cannot retroactively deduct revenue** from previously reported purchases in Ads Manager. Consequently, Meta’s machine learning algorithm optimizes to find customers with high propensity to convert upfront, completely blind to post-purchase returns. For the full engineering proof, see [[11_Assumptions_Debunked_&_Solution_Risks]].

### Mathematical Simulation: Reported ROAS vs. True Net ROAS
`[NOT IN TRANSCRIPT: Illustrative Model demonstrating the ROAS Illusion mechanics using a ₹1,00,000 spend batch and assumed ₹2,500 AOV]`

| Financial Metric | Meta Dashboard View (Sneha) `[TS 04:11]` | P&L Reality View (Aditya) `[TS 09:28]` | Variance / Evidence Tag |
|---|---|---|---|
| **Ad Spend** | ₹1,00,000 | ₹1,00,000 | `[NOT IN TRANSCRIPT: Benchmark simulation spend]` |
| **Reported / Gross GMV** | **₹5,00,000** (5.0x ROAS) | ₹5,00,000 | Pre-delivery gross sales `[TS 04:11]` |
| **Units Dispatched** (@ ₹2,500 AOV) | 200 units | 200 units | `[NOT IN TRANSCRIPT: Assumed ₹2,500 AOV]` |
| **Customer Returns & RTO** (32% combined) | 0 units (Ignored by Meta) | **64 units returned** | `[TS 02:32, 02:56 - Farhan]` |
| **Retained Gross Revenue** | ₹5,00,000 | **₹3,40,000** | ₹1,60,000 gross GMV wiped out |
| **Product COGS on Retained** (~45%) | - | -₹1,53,000 | `[NOT IN TRANSCRIPT: Assumed 45% COGS]` |
| **Forward Freight on Dispatched** (200 @ ₹100) | - | -₹20,000 | `[NOT IN TRANSCRIPT: Estimated freight]` |
| **Reverse Logistics & Repacking** (64 @ ₹210) | - | -₹13,440 | ₹160 courier `[TS 07:27]` + ₹50 pack `[NOT IN TRANSCRIPT]` |
| **12% Grade B Salvage Loss** (~8 units @ ₹1,000) | - | -₹8,000 | 12% @ 40% discount `[TS 07:27]` |
| **Net Contribution Profit** | "Massive Win" | **₹45,560** | Barely profitable |
| **Effective Net ROAS (Retained Sales / Spend)** | **5.00x** | **3.40x** | -32% revenue realization |
| **Net Contribution Margin on Campaign** | Assumed ~25%+ | **9.1%** | **Matches the collapsed company average!** `[TS 01:39]` |

---

## 🧮 Formal Metric Definitions & Formulas

For formal mathematical formulas, algebraic derivations, and definitions of **Contribution Margin**, **Reported ROAS**, **Net Realized ROAS**, and **Reverse Logistics Tariffs**, consult the master telemetry note:
👉 **[[09_Metrics_Dictionary_&_Formulas]]**

---
**Related Links**:
- [[00_Index_MOC]]
- [[01_Company_&_Business_Overview]]
- [[02_Stakeholder_Roles_&_Perspectives]]
- [[04_Channel_&_SKU_Analysis]]
- [[06_Systems_&_Data_Silos]]
- [[07_Root_Cause_Analysis_RCA]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
