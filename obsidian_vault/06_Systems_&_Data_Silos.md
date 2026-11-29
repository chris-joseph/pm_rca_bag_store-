# 06. Systems, Data Silos & Attribution Architecture

## 🔌 Current Tool Stack & Operational Landscape

During the discovery call, Farhan noted with dry humor: *"You'd need four tabs open to track an order."* `[TS 08:02]` Breltz Bags' technology stack consists of best-in-class individual SaaS tools, but they operate as completely isolated information silos with zero end-to-end data joining `[TS 14:44 - Sneha]`.

```mermaid
graph TD
    subgraph "Customer Acquisition & Ad Networks"
        META["Meta Ads Manager & CAPI<br/>(₹28L/mo spend) [TS 03:12]"]
        GOOG["Google Ads / PMax<br/>(₹9-10L/mo spend) [TS 03:12]"]
        INFL["Influencer Promo Codes<br/>(RIYA15, ANANYA15) [TS 11:43]"]
    end

    subgraph "Commerce & Order Capture"
        SHOP["Shopify D2C Store<br/>(Orders, Payments, Partial UTMs) [TS 08:05]"]
        SURV["Post-Purchase Survey<br/>('How did you hear about us?') [TS 15:01]"]
    end

    subgraph "Fulfilment & Warehouse ERP"
        UNI["Unicommerce ERP<br/>(Order routing & returns processing) [TS 08:05]"]
        SHIP["Shiprocket<br/>(Forward & Reverse 3PL Courier) [TS 08:05]"]
        QC["Warehouse Google Sheet<br/>(Order ID, SKU, Grade A/B/C) [TS 08:05, 16:38]"]
    end

    subgraph "Customer Experience & Voice"
        FRESH["Freshdesk<br/>(Customer tickets & email complaints) [TS 05:14]"]
        PHONE["CX Call Google Sheet<br/>(Manual call logs) [TS 05:51]"]
        MKT["Amazon Seller Central &<br/>Myntra Portal (Isolated CSVs) [TS 08:29]"]
    end

    META -->|Sends Purchase Event Only [TS 09:12]| SHOP
    GOOG --> SHOP
    INFL --> SHOP
    SHOP --> UNI
    UNI --> SHIP
    SHIP --> UNI
    UNI --> QC
    SHOP -.->|Disconnected Ticket| FRESH
    SHOP -.->|Disconnected Call Log| PHONE
```

---

## 🕳️ The Five Critical Data Breakage Points

### 1. The Attribution Black Hole (Ad Spend → Order ID)
- **Status Quo**: In Shopify, **only ~40% of orders contain valid UTM attribution** `[TS 08:48 - Sneha]`.
- **Causes**:
  - Instagram in-app browser sessions drop cookies when customers leave and finish purchases on desktop or Google `[TS 08:48]`.
  - Multi-Touch Disconnect: Google Search captures navigational last-clicks for demand initially seeded by Meta Reels, while Amazon Ads (`₹6L/mo` `[TS 03:12]`) runs in an isolated closed-loop marketplace.
  - WhatsApp-assisted COD orders placed by Pooja's support team carry zero UTM tags `[TS 08:48]`.
  - Post-purchase survey options conflate channels (e.g., "Instagram" vs. "Influencer" options overlap) `[TS 15:01, 15:08]`.
- **Consequence**: Sneha relies exclusively on Meta Ads Manager's modelled attribution, which claims credit for far more conversions than Shopify can substantiate `[TS 08:48]`.

### 2. The Return Blindspot in Meta CAPI (Order ID → Return Signal)
- **Status Quo**: Meta Conversions API (CAPI) receives the initial `Purchase` event when checkout is completed `[TS 04:34, 09:12]`.
- **Defect**: **Zero return, cancellation, or refund events are transmitted back to Meta** `[TS 09:12 - Sneha]`.
- **Consequence**: Meta’s ad auction algorithm treats every generated order as a 100% successful conversion. It aggressively optimizes delivery toward audience lookalikes who buy impulsively and return immediately `[TS 09:22 - Meera]`.

### 3. Qualitative Support Disconnect (Voice of Customer → Return Reason)
- **Status Quo**: When a customer requests a return in Shopify, the dropdown offers 5 static options `[TS 05:14 - Pooja]`:
  1. *Didn't like the product* (>50% of selections) `[TS 05:14]`
  2. *Size issue* `[TS 05:14]`
  3. *Received damaged* `[TS 05:14]`
  4. *Wrong item received* `[TS 05:14]`
  5. *Other* `[TS 05:14]`
- **Defect**: Customers providing detailed feedback in Freshdesk tickets (*"my 16-inch Dell doesn't fit"*, *"Sage looks grey, not green"*, *"I saw the girl fit her lunch box"*) `[TS 05:14, 10:50, 11:06]` are never mapped to the return request because support tickets rarely record the Order ID `[TS 05:51]`.
- **Consequence**: Leadership views the dropdown report and concludes customers are just fickle, ignoring solvable product-copy flaws `[TS 05:14, 06:17]`.

### 4. Operational Warehouse Disconnect (QC Grading → Marketing Feedback)
- **Status Quo**: Farhan’s warehouse team maintains a weekly returns spreadsheet `[TS 08:05, 16:38]` containing:
  - `Order ID` `[TS 16:38]`
  - `SKU & Colorway` `[TS 16:38]`
  - `Dropdown Return Reason` `[TS 16:38]`
  - `QC Grade (A, B, or C)` `[TS 16:38]`
  - `Date Received` `[TS 16:38]`
- **Defect**: This Google Sheet sits on Farhan’s desktop. It is **never joined with Shopify UTMs or Meta Ad Creative IDs** `[TS 14:44 - Sneha]`.
- **Consequence**: Sneha has no visibility that Riya’s UGC ad is producing 80% Grade A returns `[TS 06:56]`, preventing her from pausing the ad or updating its misleading copy `[TS 09:35]`.

### 5. Marketplace Siloing (Amazon & Myntra Isolation)
- **Status Quo**: Amazon and Myntra sales and return reports are manually downloaded as raw CSVs after month-end `[TS 08:29 - Farhan]`.
- **Defect**: No unified cross-channel telemetry exists to compare return rates across identical SKUs in real time.
- **Consequence**: The team took months to realize Myntra’s return rate had ballooned to 31% `[TS 02:56]` due to an outdated listing of the discontinued Commuter 30 `[TS 12:41 - Pooja]`.

---

## 🗄️ System Audit & Disconnect Matrix

| System / Platform | Primary Custodian | Data Stored | Downstream Connection | Critical Systemic Blindspot & Transcript Indicator |
|---|---|---|---|---|
| **Shopify** | Sneha (Growth) | Order value, customer info, partial UTMs `[TS 08:05]` | Pushed to Unicommerce | Only 40% attribution completeness; no post-return net revenue `[TS 08:48]` |
| **Meta Ads Manager** | Sneha (Growth) | Impressions, clicks, ad spend, reported ROAS `[TS 04:11]` | Disconnected from ERP | Optimizes on gross sales; completely blinded to returns `[TS 09:12]` |
| **Unicommerce** | Farhan (Ops) | Inventory levels, pick/pack status, return receipts `[TS 08:05]` | Pushed to Shiprocket | Process-oriented ERP; cannot compute marketing attribution or creative ROI |
| **Shiprocket** | Farhan (Ops) | AWB numbers, forward tracking, reverse pickup status `[TS 08:05]` | Manual updates | 8–10 day reverse transit tracking `[TS 07:27]` not synced to inventory replenishment |
| **Freshdesk** | Pooja (CX) | Customer tickets, grievance text, email threads `[TS 05:14]` | Isolated support tool | Rich customer feedback unlinked to Order IDs or SKU master data `[TS 05:51]` |
| **Warehouse Sheet** | Farhan (Ops) | Weekly return logs, Grade A/B/C condition `[TS 16:38]` | Manual Google Sheet | Contains the vital truth (Order ID + Grade A), but never joined with marketing data `[TS 14:44]` |

---

## 🛠️ The Ideal Unified Data Model (The Missing Join Schema)

To resolve Breltz Bags' diagnostic paralysis, Hawky.ai must engineer a unified schema connecting the customer journey from ad impression to warehouse shelf:

```mermaid
erDiagram
    AD_CREATIVE ||--o{ ORDER : "drives (via Ad ID / UTM)"
    ORDER ||--|{ ORDER_LINE_ITEM : "contains"
    ORDER_LINE_ITEM ||--o| RETURN_RECORD : "triggers"
    RETURN_RECORD ||--o| CX_TICKET : "explains"
    RETURN_RECORD ||--|| QC_LOG : "inspected_as"

    AD_CREATIVE {
        string creative_id PK
        string creative_name
        string platform "Meta / Google"
        string angle "Riya UGC / Goa Sunset"
        float spend
        float reported_roas
    }

    ORDER {
        string order_id PK
        datetime order_date
        string channel "Shopify / Amazon"
        string payment_method "Prepaid / COD"
        float gross_amount
        string utm_campaign
        string creative_id FK
    }

    ORDER_LINE_ITEM {
        string line_item_id PK
        string order_id FK
        string sku
        string colorway
        float item_price
    }

    RETURN_RECORD {
        string return_id PK
        string line_item_id FK
        datetime return_request_date
        string dropdown_reason
        float reverse_shipping_cost
    }

    CX_TICKET {
        string ticket_id PK
        string return_id FK
        string root_grievance_category "Size / Color / Defect"
        string customer_verbatim_quote
    }

    QC_LOG {
        string qc_id PK
        string return_id FK
        string condition_grade "Grade A / B / C"
        boolean can_resell_as_new
        float markdown_salvage_loss
    }
```

---

## 🚫 Deep-Dive: The CAPI Refund Fallacy & Why Meta's Auction Does Not Self-Correct

A frequent misconception in e-commerce engineering is assuming that sending refund webhooks via Meta Conversions API (CAPI) will cause Meta's delivery algorithm to automatically down-rank high-return ads and stop targeting high-return lookalikes.

### 4 Architectural Reasons Meta CAPI Does Not Auto-Correct:
1. **Validation Rejection of Negative Values**: Meta's CAPI schema explicitly rejects negative numbers in the `value` field (`value: -2500` returns an API payload error).
2. **`Refund` is a Non-Standard Custom Event**: Meta's Advantage+ Shopping and Value Optimization engines only optimize for standard events (`Purchase`). Custom `Refund` events cannot be chosen as ad auction bidding targets.
3. **Immutable Event Ledger**: Meta treats conversions as discrete, additive milestones. Receiving a subsequent `Refund` event **does not subtract revenue from the reported purchase in Ads Manager**, leaving reported ROAS frozen at 5.0x gross.
4. **Attribution Window Mismatch**: Breltz returns take 8–10 days in reverse transit `[TS 07:27]`, arriving well after Meta's standard 7-day click attribution window has closed `[TS 04:34]`.

Sneha's skepticism at `[TS 09:12]` (*"To be honest, I don't even know if it would change anything"*) was technically accurate. For a full breakdown of leadership and engineering assumption traps, see [[11_Assumptions_Debunked_&_Solution_Risks]].

---

## 🛡️ The Legitimate Architecture: Meta Audience Suppression & Marketing API Automation

Because Meta's ML will not auto-correct, Hawky's FDE architecture uses **deterministic rules**:

```mermaid
classDiagram
    class CustomAudienceContainer {
        +string audience_id "120205849302910 (The Group ID)"
        +string name "Breltz_Serial_Returner_Suppression"
        +string subtype "CUSTOM"
        +int approximate_count "2,400 matched users"
    }

    class HashedUserBatch {
        +list schema "['EMAIL_SHA256', 'PHONE_SHA256']"
        +string hash_1 "e3b0c442... (SHA-256 Email)"
        +string hash_2 "9b71d224... (SHA-256 Phone)"
    }

    class AdSetTargetingRule {
        +string campaign "Advantage+ Commuter 28L"
        +list excluded_custom_audiences "['120205849302910']"
    }

    CustomAudienceContainer "1" <-- "many" HashedUserBatch : uploaded into
    AdSetTargetingRule --> "1" CustomAudienceContainer : excludes container
```

1. **Container vs. Member Architecture**: The `audience_id` is a single container ID representing the collective group of suppressed users (e.g., serial bracket shoppers `[TS 11:50]`, active returners `[TS 07:27]`, chronic COD RTO profiles `[TS 02:32]`).
2. **Batch Ingestion**: Daily FDE pipeline normalizes customer emails/phones into SHA-256 hashes and pushes them into the container (`POST /{audience_id}/users`).
3. **Auction Exclusion**: Ad Sets are configured with `"excluded_custom_audiences": [{"id": "<audience_id>"}]`. Meta drops the auction bid to zero for any member of this group.
4. **Automated Pause Rules**: The external Net-ROAS pipeline calculates real retained contribution and executes pause commands via the Meta Marketing API (`POST /act_{id}/rules`) when true Net ROAS falls below break-even.

---
**Related Links**:
- [[00_Index_MOC]]
- [[02_Stakeholder_Roles_&_Perspectives]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[05_Timeline_of_Events]]
- [[07_Root_Cause_Analysis_RCA]]
- [[08_Problem_Statement_&_Opportunity_Matrix]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
- [[11_Assumptions_Debunked_&_Solution_Risks]]
- [[14_Interactive_Prototype_Architecture_&_Tab_Specifications]]
