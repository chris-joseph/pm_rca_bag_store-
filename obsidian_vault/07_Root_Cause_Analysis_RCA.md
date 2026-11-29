# 07. Root Cause Analysis (RCA): The Systemic Diagnostic

## 🔬 Executive RCA Summary

The collapse of Breltz Bags' contribution margin from **22% to 9%** `[TS 01:39 - Aditya]` is not an operational failure of manufacturing quality `[TS 06:56 - Farhan]`, nor is it merely customer flakiness `[TS 06:27 - Sneha]`. 

**Core Diagnostic Finding**: Breltz is trapped in a **self-reinforcing negative feedback loop** where aggressive performance marketing creates severe customer expectation distortions to maximize front-end conversion `[TS 09:53, 10:22]`. Because ad platforms are blinded to return data `[TS 09:12]` and return policies are frictionless `[TS 12:05]`, the company scales ad campaigns that maximize returns `[TS 04:11]`, incurring compounding logistics and salvage costs that extinguish profitability `[TS 07:27]`.

---

## 🐟 Ishikawa (Fishbone) Diagram

```mermaid
graph LR
    subgraph "Ishikawa / Fishbone: Breltz Bags Margin Collapse"
        direction LR
        RCA_ROOT["<b>PROBLEM: Contribution Margin Collapsed from 22% to 9% (30% Blended Returns) [TS 01:39, 02:07]</b>"]

        CAT_MKT["<b>1. Marketing & Creatives</b>"]
        CAT_PROD["<b>2. Product & Listing</b>"]
        CAT_CX["<b>3. CX & Return Policy</b>"]
        CAT_DATA["<b>4. Systems & Attribution</b>"]
        CAT_OPS["<b>5. Operations & Logistics</b>"]

        CAT_MKT --> RCA_ROOT
        CAT_PROD --> RCA_ROOT
        CAT_CX --> RCA_ROOT
        CAT_DATA --> RCA_ROOT
        CAT_OPS --> RCA_ROOT

        M1["Agency edited ad copy to 'Fits 16-inch laptops' [TS 10:22]"] --> CAT_MKT
        M2["Riya UGC ad uses petite model + 13-inch Air to look huge [TS 09:53, 10:45]"] --> CAT_MKT
        M3["Sunset Goa reel uses warm filters distorting Sage & Rose [TS 11:20]"] --> CAT_MKT
        M4["Creatives approved via WhatsApp without product review [TS 16:25]"] --> CAT_MKT

        P1["Commuter v2 capacity reduced from 30L to 28L (15.6-inch max) [TS 04:44, 10:31]"] --> CAT_PROD
        P2["Myntra listing displays discontinued Commuter 30 with old photos [TS 12:41]"] --> CAT_PROD
        P3["Website lacks visual scale (cm text hidden in specs tab) [TS 13:11]"] --> CAT_PROD
        P4["Amazon has 2,400 photo reviews and human silhouette graphic [TS 13:11]"] --> CAT_PROD

        C1["Unconditional Free Returns introduced at Diwali (+18% conversion) [TS 12:05, 12:11]"] --> CAT_CX
        C2["Customers 'bracket' (order Black + Sage, return one for free) [TS 11:50]"] --> CAT_CX
        C3["Dropdown return reason has 5 generic codes (>50% 'Didn't like') [TS 05:14]"] --> CAT_CX
        C4["₹49 COD fee abandoned due to conversion drop [TS 13:33]"] --> CAT_CX

        D1["Meta CAPI only receives Purchase event; returns never fed back [TS 09:12]"] --> CAT_DATA
        D2["Sneha optimizes for 5.0x gross ROAS; net ROAS is ~1.8x [TS 04:11] [NOT IN TRANSCRIPT: Net ROAS model]"] --> CAT_DATA
        D3["Shopify UTMs missing for 60% of orders [TS 08:48]"] --> CAT_DATA
        D4["Warehouse QC sheet (Grade A/B/C) unjoined to Ad IDs [TS 14:44, 16:38]"] --> CAT_DATA

        O1["75-80% of Commuter returns are Grade A (unused, pristine) [TS 06:56]"] --> CAT_OPS
        O2["Reverse shipping costs ₹140-180 per returned package [TS 07:27]"] --> CAT_OPS
        O3["12% of returns degraded to Grade B (seconds sale @ 40% off) [TS 07:27]"] --> CAT_OPS
        O4["Reverse transit takes 8-10 days (300 units stranded in stockouts) [TS 07:27]"] --> CAT_OPS
    end
```

---

## ❓ The 5-Whys Diagnostic Drill-Down

### Line of Inquiry: Why Did Profitability Disappear Despite 40% Growth?

```mermaid
flowchart TD
    W1["<b>Why 1: Why did Contribution Margin collapse from 22% to 9%? [TS 01:39]</b><br/>Because returns reached ~30% overall [TS 02:07], costing ₹440+ per returned unit across reverse logistics (₹140-180) [TS 07:27], repackaging, 12% salvage write-downs (40% discount) [TS 07:27], and inventory stockouts [TS 07:27]."]
    W2["<b>Why 2: Why are returns so high when 75-80% are pristine Grade A? [TS 06:56]</b><br/>Because customers are not returning broken bags; they are returning bags that do not match their pre-purchase expectations regarding laptop fit, volume, and colorway [TS 05:14, 06:04, 10:50]."]
    W3["<b>Why 3: Why did customer expectations fail to match product reality?</b><br/>Because performance ads falsely claimed 'Fits 16-inch laptops' [TS 09:53, 10:22], UGC videos featured petite creators making the 28L bag appear huge [TS 09:53], influencer reels used sunset filters [TS 11:20], and Myntra showed the old Commuter 30 [TS 12:41]."]
    W4["<b>Why 4: Why did marketing scale campaigns with distorted expectations?</b><br/>Because Meta's algorithm and Sneha's dashboard reported 4.5x - 5.0x ROAS [TS 04:11]. Meta receives only the Purchase event and is completely blind to returns [TS 09:12], so it optimized delivery to high-return buyer profiles [TS 09:22]."]
    W5["<b>Why 5: Why did leadership allow this feedback loop to persist for 6 months?</b><br/>Because internal data systems are completely siloed [TS 08:02, 14:44]. Marketing sees Meta ROAS, Operations sees warehouse logs, CX sees Freshdesk tickets, and Aditya sees P&L [TS 06:17]. Nobody joined Order IDs across systems to reveal Net ROAS [TS 14:44]."]

    W1 --> W2
    W2 --> W3
    W3 --> W4
    W4 --> W5
```

---

## 🏛️ The Four Foundational Root Causes

### 1. Expectation vs. Reality Distortion (Product-Marketing Disconnect)
- **The Physical Specification**: Commuter 28L v2 was re-engineered in February to be slimmer and more structured, with a fixed padded sleeve rated officially for **15.6-inch laptops** `[TS 04:44, 10:31 - Aditya, Farhan]`. 
- **The Advertising Misrepresentation**: To increase ad click-through rates, the external performance marketing agency modified ad copy in March to claim: *"Fits up to 16-inch laptops"* `[TS 09:53, 10:22 - Sneha]`. Furthermore, Riya's viral UGC video used a petite model and a small 13-inch MacBook Air `[TS 09:53, 10:45 - Sneha]`, making the bag appear cavernous.
- **The Customer Experience**: Pooja confirmed receiving multiple tickets stating:
  > *"I saw the girl put her laptop and lunch box and everything, mine doesn't fit like that."* `[TS 10:50]`
- **The Color Distortion**: Sage Green and Dusty Rose colorways were promoted via an influencer reel filmed at sunset in Goa with warm golden-hour filters `[TS 11:20 - Sneha]`. In ambient daylight, Sage appears grey/olive and Dusty Rose appears brown `[TS 11:06 - Pooja]`, driving high return volume `[TS 14:09 - Farhan]`.
- **The Marketplace Lag**: Myntra still hosts imagery for the discontinued Commuter 30 with its detachable laptop sleeve and 30L title `[TS 12:41 - Pooja]`, driving a catastrophic **31% return rate** `[TS 02:56 - Farhan]`.

### 2. Perverse Performance Marketing Incentives (The Gross ROAS Trap & CAPI Fallacy)
- **The Incentive**: Sneha Kulkarni is incentivized to scale ad sets delivering >3.0x reported ROAS on Meta `[TS 04:11]`.
- **The Technical Flaw**: Meta Conversions API (CAPI) and Pixel track only the front-end `Purchase` event `[TS 04:34, 09:12]`. As Sneha observed at `[TS 09:12]`, sending refunds does not automatically change Meta's bidding model because Meta rejects negative values and cannot retroactively un-learn conversion credit in Advantage+ campaigns.
- **The Consequence**: The machine learning algorithm learns that users who click punchy copy convert at high rates, so it finds more lookalike users `[TS 09:22 - Meera]`. In reality, while these ads report **4.5x – 5.0x gross ROAS** `[TS 04:11]`, their post-return **Net ROAS is only ~1.8x – 2.1x** `[NOT IN TRANSCRIPT: Derived Model]`, dragging company margins down to 9% `[TS 01:39]`.
- **Detailed Deconstruction**: See [[11_Assumptions_Debunked_&_Solution_Risks]] for why external attribution and automated pause rules are required instead of relying on Meta's internal AI.

### 3. Zero-Friction Policy & Behavioral Exploitation ("Bracketing")
- **The Policy**: In an effort to drive aggressive top-line growth last Diwali, Aditya Menon introduced **unconditional free returns on all prepaid website orders**, boosting checkout conversion by +18% `[TS 12:05, 12:11 - Aditya]`.
- **The Customer Exploitation**: Consumers adopted "bracketing"—purchasing two colorways (e.g., Black and Sage Green) with the predetermined intention of keeping one and returning the other for free `[TS 11:50 - Pooja]`.
- **The Unit Economics Penalty**: When a customer brackets two bags and returns one, Breltz pays **two forward shipments + ₹140–180 reverse courier + repackaging** `[TS 02:32, 07:27]`, wiping out the entire operating profit of the retained bag.

### 4. Disconnected Data Architecture & Diagnostic Paralysis
- **The Silos**:
  - Shopify holds partial UTMs (~40%) `[TS 08:48]`.
  - Meta holds ad spend and gross purchase events `[TS 04:11, 09:12]`.
  - Unicommerce holds inventory routing `[TS 08:05]`.
  - Shiprocket holds forward and reverse logistics costs `[TS 07:27, 08:05]`.
  - Freshdesk holds authentic customer complaints (unlinked to Order IDs) `[TS 05:14, 05:51]`.
  - Google Sheets holds warehouse QC grades (unlinked to Marketing Campaign IDs) `[TS 08:05, 14:44, 16:38]`.
- **The Executive Stalemate**: Because the leadership team could not query across these systems, weekly executive meetings devolved into subjective debates ("gut feelings") between Ops, Marketing, and CX `[TS 06:17 - Aditya]`, delaying decisive remedial action for two full quarters.

---
**Related Links**:
- [[00_Index_MOC]]
- [[02_Stakeholder_Roles_&_Perspectives]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[04_Channel_&_SKU_Analysis]]
- [[05_Timeline_of_Events]]
- [[06_Systems_&_Data_Silos]]
- [[08_Problem_Statement_&_Opportunity_Matrix]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
