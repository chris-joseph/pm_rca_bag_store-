# 04. Channel & SKU Return Analysis

## 📊 Cross-Channel Performance Benchmark

A central insight from the discovery call is that product return rates vary dramatically depending on the sales channel `[TS 02:56 - Farhan]`. Because the underlying physical product is identical across channels, **channel variances isolate the impact of customer expectations, listing accuracy, and buyer behavior.**

```mermaid
xychart-beta
    title "Return / RTO Rate by Sales Channel (%) [TS 02:32, 02:56]"
    x-axis ["Amazon", "Website (Prepaid)", "Website (COD RTO)", "Myntra"]
    y-axis "Return / RTO %" 0 --> 35
    bar [13.5, 21.5, 17.5, 31.0]
```

### Cross-Channel Diagnostic Breakdown

| Channel | Return / RTO Rate `[TS 02:32, 02:56]` | Information Architecture | Friction & Policies | Root Cause of Variance & Transcript Citation |
|---|---|---|---|---|
| **Amazon** | **13% – 14%** *(Benchmark)* | • **2,400+ authentic reviews** `[TS 13:11]`<br>• User photo section showing real-world bags `[TS 13:11]`<br>• **Visual human-scale dimension infographic** `[TS 13:11]` | Structured return window; customers inspect reviews before buying. | **Realistic Expectations**: Shoppers visually understand physical size, laptop capacity, and true color before checkout `[TS 13:11 - Sneha]`. |
| **Website (D2C)** | **21% – 22% Customer Returns**;<br>**17% – 18% COD RTO** | • Dimensions listed only in text (cm) inside hidden "Specifications" tab `[TS 13:11]`<br>• Studio-lit photos only `[TS 11:20]`<br>• No real-world laptop comparison | **Unconditional Free Returns** on prepaid orders since Diwali (+18% conversion) `[TS 12:05, 12:11]`.<br>₹49 COD fee tested and abandoned `[TS 13:33]`. | **Bracketing & Expectation Gap**: Zero-friction returns incentivize buying multiple colors `[TS 11:50]`. Riya UGC ad creates false impression of cavernous space `[TS 09:53, 10:50]`. |
| **Myntra** | **31%** *(Disaster)* | • **Outdated listing** showing discontinued Commuter 30 `[TS 12:41]`<br>• Incorrect images displaying detachable laptop sleeve `[TS 12:41]`<br>• Title states 30L instead of 28L `[TS 12:41]` | Apparel-centric buyer mindset; high cross-category return culture `[TS 12:35]`. | **Blatant Misrepresentation**: Customers order expecting a 30L bag with a zip-in sleeve and receive a 28L bag with a sewn-in sleeve `[TS 12:41 - Pooja]`. |
| **Corporate B2B** | **~0%** `[TS 01:19]` | Detailed sample evaluation before PO issuance; no consumer buyer remorse. | Non-returnable bulk orders. | Commercial clarity eliminates post-purchase surprises `[TS 01:19 - Aditya]`. |

---

## 🎒 SKU-Level Return Dissection

Return volume and return propensity are highly concentrated in specific product models and color variants `[TS 14:09 - Farhan]`.

```mermaid
graph TD
    subgraph "SKU Return Categorization [TS 14:09]"
        C1["Commuter 28L Black: #1 Volume Returner [TS 14:09]"]
        C2["Commuter 28L Sage Green: Highest % Returner [TS 14:09]"]
        C3["Commuter 28L Dusty Rose: Highest % Returner [TS 14:09]"]
        C4["Voyager 40L Duffle: High % Returner [TS 14:09]"]
        C5["Kids' School Bags: Almost Zero Returns [TS 14:09]"]
    end
    style C1 fill:#ffcccc,stroke:#cc0000
    style C2 fill:#ffdddd,stroke:#cc0000
    style C3 fill:#ffdddd,stroke:#cc0000
    style C5 fill:#ccffcc,stroke:#00aa00
```

### Detailed SKU Breakdown Matrix

| SKU Name | Share of Web Sales | Return Rate Propensity `[TS 14:09]` | Reported Customer Grievance | Operational & Marketing Driver |
|---|---|---|---|---|
| **Commuter 28L (Black)** | ~18% `[NOT IN TRANSCRIPT: Estimated share of 30% web rev]` | **#1 Highest in Company (Absolute Volume)** `[TS 14:09]` | "Smaller than expected", "My laptop doesn't fit properly." `[TS 05:14]` | Agency ad copy claims *"Fits up to 16-inch laptops"* `[TS 09:53]`; official spec is 15.6" `[TS 10:22, 10:31]`. |
| **Commuter 28L (Sage Green)** | ~7% `[NOT IN TRANSCRIPT: Estimated share]` | **#1 Highest in Company (Percentage)** `[TS 14:09]` | "Color looks different; more grey than green in person." `[TS 11:06]` | Studio lighting renders bright sage; ambient daylight looks muted olive/grey `[TS 11:06 - Pooja]`. |
| **Commuter 28L (Dusty Rose)** | ~5% `[NOT IN TRANSCRIPT: Estimated share]` | **#2 Highest in Company (Percentage)** `[TS 14:09]` | "Color looks brown in person, not pink/rose." `[TS 11:06]` | Top ad is an influencer reel shot at sunset in Goa with warm golden-hour filters `[TS 11:20 - Sneha]`. |
| **Voyager 40L Duffle** | ~10% `[NOT IN TRANSCRIPT: Estimated share]` | High % `[TS 14:09]` | "Too bulky for daily use" `[NOT IN TRANSCRIPT: Context]` | Travel range backpack used for daily commute `[TS 00:47, 14:09]`. |
| **Kids' School Bags** | ~8% `[NOT IN TRANSCRIPT: Estimated share]` | **Near 0% ("Almost never come back")** `[TS 14:09]` | None; high customer satisfaction. | Purchased by repeat parents through WhatsApp broadcasts who already know quality `[TS 14:26 - Pooja]`. |

---

## 🛍️ The "Bracketing" Behavioral Trap

Pooja Iyer (Customer Experience Lead) revealed a major consumer behavior pattern emerging after Breltz introduced free returns:
> *"During the big sales, we see a lot of people ordering the same bag in two colours. Like the Commuter in black and in sage. And then returning one. Returns are free on the website for prepaid orders, so it costs them nothing."* `[TS 11:50]`

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant Web as Breltz Website
    participant 3PL as Logistics (Shiprocket)
    participant WH as Warehouse (Farhan)

    Customer->>Web: Orders Commuter in Black + Sage Green (Prepaid) [TS 11:50]
    Note over Customer,Web: Free shipping & unconditional free returns [TS 12:05]
    Web->>3PL: Ships 2 bags (Forward freight incurred) [TS 02:32]
    3PL->>Customer: Delivers both bags
    Note over Customer: Keeps Black; requests return on Sage ("Didn't like product") [TS 05:14, 11:50]
    Web->>3PL: Generates reverse pickup label
    3PL->>WH: Delivers Sage back (Reverse cost: ₹140-180, 8-10 days transit) [TS 07:27]
    WH->>WH: QC inspection, tag replacement, polybag [TS 07:27]
    Note over WH: 12% probability bag is degraded to Grade B (40% discount) [TS 07:27]
    Note over Customer,WH: Net outcome: Breltz pays forward + reverse freight + handling to sell 1 bag!
```

### Impact on Breltz Unit Economics
- When a customer brackets two bags and returns one, Breltz pays **two forward shipments + one reverse shipment (₹140-180) + repackaging**.
- Total logistics friction on that single retained order exceeds **₹360 – ₹420** `[NOT IN TRANSCRIPT: Calculated Unit Impact]`, wiping out the entire operating profit of the retained bag.

---
**Related Links**:
- [[00_Index_MOC]]
- [[01_Company_&_Business_Overview]]
- [[02_Stakeholder_Roles_&_Perspectives]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[05_Timeline_of_Events]]
- [[07_Root_Cause_Analysis_RCA]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
