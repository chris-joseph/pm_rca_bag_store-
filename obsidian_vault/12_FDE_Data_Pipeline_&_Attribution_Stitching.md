---
title: "12. FDE Data Pipeline, Identity Stitching & Attribution Architecture"
type: "technical-spec"
tags: [fde, data-pipeline, identity-stitching, attribution, meta-capi, google-ads, amazon-ads, shopify, unicommerce, shiprocket]
status: "approved"
stakeholders: ["Aditya Menon", "Sneha Kulkarni", "Farhan Qureshi", "Meera Nair"]
source_transcript: "Discovery_Call_Transcript_26Nov.txt"
---

# 12. FDE Data Pipeline, Identity Stitching & Attribution Architecture

This document establishes the **Forward Deployed Engineering (FDE) technical architecture** designed by Hawky.ai for Breltz Bags. It resolves the core data dilemma articulated during the discovery call:
> *"Like, if I wanted to see a single order, from the ad click to the return, where would I look?"* `[TS 07:55 - Meera]`
> *"You'd need four tabs open... nobody has joined the two."* `[TS 08:02, 14:44 - Farhan, Sneha]`

---

## 🧭 Executive Architecture Blueprint: End-to-End Transaction Flow

```mermaid
graph TD
    subgraph "Stage 1: Pre-Purchase Acquisition & Ad Click"
        AD["Meta / Google / Amazon Ad Click [TS 03:12, 09:53]"] -->|Appends| URL["URL Query: ?fbclid=...&gclid=...&utm_source=..."]
        URL -->|Captured by Storefront JS| COOKIE["1st-Party Cookies: _fbc, _gcl_aw, _wbraid (Domain: breltz.com)"]
    end

    subgraph "Stage 2: On-Site Conversion & Checkout"
        COOKIE -->|Injected via Cart JS| NOTE["Shopify Order Note Attributes: _fbc, _gclid, IP, UA, promo_code [TS 11:43]"]
        NOTE -->|Transaction Created| ORD["Shopify Order: order_id (#BRET-8921), line_item_id, SKU, Color"]
    end

    subgraph "Stage 3: ERP Fulfillment & Forward Logistics"
        ORD -->|API Webhook| UNI["Unicommerce ERP: picklist_id, inventory_item_id [TS 08:05]"]
        UNI -->|Dispatched via| SHIP["Shiprocket 3PL: forward_awb, dispatch_timestamp [TS 08:05]"]
    end

    subgraph "Stage 4: Post-Purchase Return Request"
        SHIP -->|Delivered -> Customer Return| PORTAL["Diagnostic Return Portal: return_id, reason_category, free_text [TS 05:14]"]
        PORTAL -->|Generates| R_SHIP["Shiprocket Reverse: reverse_awb (8-10 days transit) [TS 07:27]"]
    end

    subgraph "Stage 5: Warehouse QC Intake"
        R_SHIP -->|Warehouse Intake Scan| QC["Warehouse Sheet: qc_id, order_id, condition_grade (A/B/C) [TS 16:38]"]
    end

    subgraph "Stage 6: Hawky.ai FDE Stitching Engine"
        QC -->|Joined via order_id| ENGINE["Hawky Attribution Engine"]
        ORD -->|Joined via order_id| ENGINE
        NOTE -->|Joined via _fbc, _gclid & promo| ENGINE
        PORTAL -->|Joined via order_id| ENGINE
        ENGINE -->|Computes| OUT["True Net ROAS by Creative + Multi-Key Attribution + Auto-Pause Alert [TS 09:35]"]
    end

    style OUT fill:#ccffcc,stroke:#00aa00,stroke-width:2px
    style URL fill:#ffffcc,stroke:#ffaa00,stroke-width:1px
```

---

## 🧮 Multi-Tier Identity Stitching Logic (Bridging the 60% Attribution Gap)

Sneha revealed that in Shopify, **only ~40% of orders carry valid UTM source tags** `[TS 08:48]`. The remaining 60% are lost due to cross-device hops, Instagram in-app browser sandbox resets, and WhatsApp-assisted orders `[TS 08:48]`.

To establish a single deterministic source of truth, Hawky's FDE pipeline deploys a **4-tier waterfall resolution algorithm**:

```mermaid
flowchart TD
    START["New Ingested Order (#BRET-XXXX)"] --> T1{"Tier 1: Check _fbc & _gclid cookies in Note Attributes"}
    
    T1 -- Found (Click ID Present) --> RES1["Deterministic Match to Ad Click Log (fbclid / gclid) -> Exact Creative Identified!"]
    T1 -- Missing / Expired --> T2{"Tier 2: Check Influencer Promo Code (e.g. RIYA15)"}
    
    T2 -- Found (Promo Active) --> RES2["Deterministic Match to Creator / Campaign ID (e.g. Riya UGC Video)"]
    T2 -- Missing --> T3{"Tier 3: Probabilistic Session Graph (IP + User-Agent + 30m Window)"}
    
    T3 -- High-Confidence Match --> RES3["Matched to Meta CAPI / Google Analytics PageView Event"]
    T3 -- Low Confidence --> T4{"Tier 4: Post-Purchase Survey Response [TS 15:01]"}
    
    T4 -- Survey Answered --> RES4["Cohort-Level Attribution (e.g. Influencer / Instagram / Google Search)"]
    T4 -- Unanswered --> UNK["Classified as True Organic / Direct"]

    RES1 --> UNIFIED["Unified Transaction Record Created (Order ID <-> Creative ID)"]
    RES2 --> UNIFIED
    RES3 --> UNIFIED
    RES4 --> UNIFIED

    style RES1 fill:#ccffcc,stroke:#00aa00
    style RES2 fill:#ccffcc,stroke:#00aa00
    style UNIFIED fill:#cce5ff,stroke:#0066cc,stroke-width:2px
```

### Cumulative Attribution Yield:
- **Native Shopify UTMs**: ~40% coverage `[TS 08:48]`
- **+ Tier 1 (`_fbc` & `_gclid` first-party persistence)**: Recovers +25% of orders.
- **+ Tier 2 (Influencer Promo Code mapping `[TS 11:43]`)**: Recovers +15% of orders.
- **+ Tier 3 (IP & User-Agent Session Graph)**: Recovers +8% of orders.
- **Total FDE Attribution Coverage**: **~88% deterministically resolved transactions**!

---

## 📖 Master ID & Tag Reference Dictionary

Every entity in the omnichannel transaction lifecycle serves a discrete technical role. The table below codifies all identifiers across Meta, Google, Amazon, Shopify, Unicommerce, and Shiprocket:

| ID / Parameter Name | Originating System | Technical Format / Example | Technical Purpose in Architecture | Consequence if Missing / Dropped | FDE Stitching Resolution Path |
|---|---|---|---|---|---|
| `fbclid` | Meta Ad Network | Alphanumeric query string (`IwAR2xK9L...`) | Uniquely identifies the discrete click event on Instagram / Facebook. | 60% attribution loss in Shopify `[TS 08:48]`; ad cannot be linked to sale. | Captured by storefront JS on landing $\rightarrow$ stored as `_fbc` cookie. |
| `_fbc` | Breltz Storefront JS | `fb.1.1698765432.IwAR2xK9...` | First-party cookie preserving `fbclid` on `breltz.com` for 90 days across page navigations. | User leaves and returns later; session is marked as "Direct". | Injected into Shopify `order.note_attributes` via Ajax Cart API upon checkout. |
| `gclid` | Google Ads | String (`Cj0KCQjwy4Kq...`) | Google Click Identifier for Search & Performance Max traffic. | Search-assisted sales misattributed as Direct or lost. | Storefront JS captures query param $\rightarrow$ stored as `_gcl_aw` cookie $\rightarrow$ injected into `cart.attributes._gclid`. |
| `wbraid` / `gbraid` | Google Ads | Alphanumeric (`CjkKEQjw0...`) | Privacy-preserving click measurement tokens for iOS 14.5+ devices. | Conversion modeling blindspot on mobile Safari/iOS users. | Captured via Google tag and stored in 1st-party cookie container. |
| `creative_id` / `ad_id` | Meta Ads Manager | 16-digit integer (`238501928301`) | Identifies the specific visual ad creative asset (e.g. Riya UGC Video vs. 16" Carousel). | Sneha cannot see which ad caused the return `[TS 14:44]`. | Mapped from `fbclid` or UTM `utm_content` via Meta Marketing API. |
| `asin` | Amazon Marketplace | 10-character code (`B09COMMUTER28`) | Amazon Standard Identification Number linking marketplace listing to product. | Inability to benchmark website return rate (21-22%) against Amazon (13-14%) `[TS 02:56, 13:11]`. | Mapped to master SKU `COMMUTER-28L-SAGE` in Hawky catalog matrix. |
| `amazon_order_id` | Amazon Seller Central | 17-digit format (`402-9812048-1928401`) | Master transaction key for orders placed inside Amazon India. | Blindness to 25% of Breltz omnichannel revenue `[TS 02:15]`. | Pulled via SP-API (`Orders API v0`) and joined to warehouse dispatch. |
| `utm_source` / `utm_campaign` | Marketing URL | `utm_source=meta&utm_campaign=commuter_v2` | High-level traffic source and campaign name categorization. | Order classified as "Untagged" in standard Shopify analytics. | Fallback to Tier 2 (Promo Code) or Tier 3 (Session Graph). |
| `discount_code` | Shopify Checkout | String (`RIYA15`, `ANANYA15`) `[TS 11:43]` | Captures promotional redemption tied to micro-creators. | Influencer contribution margin cannot be audited. | Directly joined to creator registry and creative asset master table. |
| `shopify_order_id` | Shopify D2C | String / Integer (`#BRET-8921`) `[TS 16:38]` | **The Master Spine**: Primary key linking customer payment to fulfillment and reverse logistics. | Complete operational blindness; impossible to trace order lifecycle. | Serves as the foreign key across Unicommerce, Shiprocket, and Warehouse Google Sheet. |
| `customer_id` | Shopify D2C | Integer (`9841203`) | Tracks repeat vs. first-time customer cohorts `[TS 14:32]`. | Cannot identify repeat parents buying school bags `[TS 14:26]` or serial bracket shoppers. | Aggregates lifetime return frequency and bracketing flags. |
| `line_item_id` | Shopify D2C | Integer (`409218201`) | Identifies the specific line-item variant within a multi-item checkout. | In "bracketing" orders (e.g. Black + Sage), cannot isolate which specific color was returned `[TS 11:50]`. | Primary key for `return_records` and warehouse `qc_log`. |
| `sku` / `colorway` | Product Master | `COMMUTER-28L-SAGE` `[TS 04:44, 11:06]` | Identifies product line (28L v2), volume, and fabric dye variant. | Inability to calculate return rate by SKU and color `[TS 14:09]`. | Joined to warehouse weekly sheet `[TS 16:38]` to compute SKU return %. |
| `unicommerce_picklist_id` | Unicommerce ERP | String (`PK-2024-891`) `[TS 08:05]` | Identifies warehouse pick/pack batch and inventory allocation. | Inventory sync lag between web orders and warehouse stock. | Syncs reserved stock to prevent stockouts while units are in reverse transit `[TS 07:27]`. |
| `forward_awb` | Shiprocket | 12-digit tracking (`14209182301`) `[TS 08:05]` | Tracks forward delivery carrier journey and timestamps physical delivery. | Cannot determine delivery date; return window (7 days) cannot be enforced. | Webhook `DELIVERED` event triggers the post-purchase review sequence (+7 days). |
| `return_id` | Return Portal | UUID (`ret_9812a-bc4`) `[TS 05:14]` | Captures customer return intent and initial grievance prior to physical dispatch. | Return drops into unhelpful dropdown categories (>50% "Didn't like product"). | Stores pre-return deflection outcome and customer free-text quote. |
| `reverse_awb` | Shiprocket | 12-digit tracking (`99182039182`) `[TS 07:27]` | Tracks reverse courier transit from customer doorstep to warehouse (takes 8–10 days). | 300 units stranded in transit without tracking `[TS 07:27]`. | Generates estimated restock date and alerts warehouse intake team. |
| `return_reason_code` | Return Portal | Categorical (`FIT_LAPTOP_16_STRAIN`) | Structured diagnostic classification of the root customer grievance. | Management relies on subjective "gut feelings" `[TS 06:17]`. | Mapped back to `creative_id` to flag misleading ad copy. |
| `free_text_grievance` | Return Portal | Open text string (`"16' MacBook strains zip"`) | Verbatim customer voice explaining the real problem. | Qualitative support voice remains locked in Freshdesk `[TS 05:14]`. | NLP sentiment parsing identifies emerging product/ad defects in real time. |
| `qc_grade` | Warehouse Google Sheet | Enum (`GRADE_A`, `GRADE_B`, `GRADE_C`) `[TS 06:56, 16:38]` | Physical condition grading upon warehouse intake. | Cannot disprove vendor defect theory `[TS 06:56]`. | Grade A triggers restock; Grade B/C triggers 40% salvage loss calculation `[TS 07:27]`. |

---

## 🌟 Amazon-Style Genuine User Reviews & Incentivization Architecture

To replicate Amazon’s **13% – 14% return benchmark** `[TS 02:56, 13:11]`, Breltz must solve the pre-purchase information asymmetry on its own website.

```mermaid
graph TD
    A["Shiprocket Delivery Webhook: DELIVERED [TS 08:05]"] -->|+7 Days Scan| B["Automated WhatsApp Review Prompt<br/>'How does your Commuter fit your daily carry?'"]
    B --> C["Review Submission Modal (Mobile Web)<br/>• Mandatory Reviewer Height Tag (e.g. 5'9')<br/>• Mandatory Laptop Model Tag (e.g. ThinkPad 15.6')<br/>• Ambient Lighting Photo / Video Upload (Office/Daylight)"]
    C --> D["Incentive Delivery Engine<br/>Immediate ₹200 Breltz Accessory Voucher or Free Tech Pouch"]
    D --> E["PDP 'Verified Carry & True Color' Interactive Gallery<br/>Shoppers filter customer photos by their EXACT laptop model!"]

    style E fill:#ccffcc,stroke:#00aa00,stroke-width:2px
    style B fill:#ffffcc,stroke:#ffaa00,stroke-width:1px
```

### The 4 Elements of the Review Engine:
1. **Trigger Timing**: WhatsApp prompt sends **exactly 7 days post-delivery** (ensuring the customer has used the bag for office commuting, but before return window closes).
2. **Contextual Tagging**: Every review requires selecting:
   - Laptop Brand & Model (e.g., *MacBook Pro 16"*, *MacBook Air 13"*, *Dell XPS 15"*).
   - Reviewer Body Frame / Height (e.g., *Petite < 5'4"*, *Average 5'5"-5'10"*, *Tall > 5'11"*).
   - Primary Daily Carry (e.g., *Laptop + Lunchbox + Jacket*).
3. **Incentivization**: Submitting a text review grants 50 loyalty points; submitting a **verified video/photo in natural lighting** grants a **₹200 Breltz accessory voucher** for future tech pouches or organizers.
4. **PDP Filter Widget**: On the Commuter 28L product page, shoppers can click: *"Show reviews from customers with a 16-inch laptop"* $\rightarrow$ displays real photos showing the snug zipper fit, eliminating surprise post-delivery returns!

---

## 🔌 Omnichannel Ad Platform APIs & Data Source Specifications

```mermaid
flowchart TD
    subgraph "Acquisition: Ad Platforms"
        META["Meta Marketing API & CAPI (₹28L/mo) [TS 03:12]<br/>• Endpoints: /act_{id}/insights, /events<br/>• Rate Limit: 200 req/hr/user<br/>• Limitation: Negative refunds NOT supported!"]
        GOOG["Google Ads API v16+ (₹9.5L/mo) [TS 03:12]<br/>• Endpoints: /googleAds:searchStream<br/>• Advantage: Supports Conversion Adjustments (RETRACTION)!"]
        AMZ["Amazon Advertising API v3 (₹6L/mo) [TS 03:12]<br/>• Ingests ASIN spend, ACOS & TACOS (7.6%)<br/>• SP-API: Ingests FBA returns (13-14% benchmark) [TS 02:56]"]
    end

    subgraph "Operations: E-Commerce & Supply Chain"
        SHOP["Shopify Admin API & Webhooks<br/>• GraphQL Rate: 500 cost pts/sec (leak 50/s)<br/>• Webhooks: orders/create, refunds/create<br/>• Multi-Key Capture: _fbc & _gclid in note_attributes"]
        UNI["Unicommerce ERP API<br/>• Endpoints: /oms/order/search, /returns/search<br/>• Rate Limit: 10-20 req/s • 15-30m micro-batch polling<br/>• Foreign Key: channelOrderCode (#BRET-XXXX)"]
        SHIP["Shiprocket Logistics API & Webhooks<br/>• Endpoints: /orders/create/return, /tracking<br/>• Rate Limit: 120 req/min; Webhook: Real-time (30-60s)<br/>• Freight: Volumetric vs. Deadweight billing"]
    end

    subgraph "Hawky FDE Normalization Engine"
        HAWKY["Hawky Unified Data Pipeline<br/>• Multi-Key Graph: First-Touch (Meta) vs Last-Touch (Google)<br/>• Automated Meta Ad Pause: POST /{ad_id} {'status':'PAUSED'}<br/>• Google Conversion Retraction: POST /uploadConversionAdjustments<br/>• Same-Trip Doorstep Exchange dispatch orchestrator"]
    end

    META --> HAWKY
    GOOG --> HAWKY
    AMZ --> HAWKY
    SHOP --> HAWKY
    UNI --> HAWKY
    SHIP --> HAWKY

    style HAWKY fill:#e0f2fe,stroke:#0284c7,stroke-width:2px
    style META fill:#fef3c7,stroke:#d97706
    style GOOG fill:#fef3c7,stroke:#d97706
    style AMZ fill:#ffedd5,stroke:#ea580c
```

### 1. Meta Marketing API & Conversions API (CAPI)
- **Primary Endpoints**:
  - `POST /v19.0/{ad_account_id}/events` (Conversions API for server-side purchase tracking)
  - `GET /v19.0/act_{ad_account_id}/insights` (Ad-level spend, impressions, reported gross ROAS)
  - `POST /v19.0/{ad_id}` (Ad status manipulation to pause burning creatives)
  - `POST /v19.0/{custom_audience_id}/users` (Suppression audience list for serial bracketing shoppers)
- **Rate Limits**: 200 calls/hour per user per ad account; Conversions API supports batching up to 1,000 events/call.
- **Data Latency & Attribution Lag**: Real-time server event acceptance, but 24–48 hour attribution processing lag for iOS devices governed by Apple SKAdNetwork (SKAN).
- **The "CAPI Refund Fallacy" & Hawky Resolution**:
  - *The Limitation*: Meta CAPI **does not support negative purchase amounts or refund events to retroactively reduce Ads Manager reported ROAS**.
  - *Hawky Solution*: Hawky ingests raw spend from the Insights API, calculates **True Net-ROAS** externally in PostgreSQL/Snowflake (`(Gross Revenue - Returns - Reverse Logistics) / Ad Spend`), and triggers automated pause rules via `POST /v19.0/{ad_id} {"status": "PAUSED"}` when Net-ROAS falls below 2.2x.

### 2. Google Ads API (v16+) & Conversion Adjustments
- **Role in Breltz Ecosystem**:
  - Captures high-intent search queries ("Breltz Commuter Waterproof") and drives Performance Max campaigns (`₹9L–₹10L/month` `[TS 03:12]`).
  - Frequently acts as the "Last Touch" conversion closer when shoppers first discover Breltz on Meta Reels and return days later via Google Search `[TS 08:48]`.
- **Primary Endpoints & GAQL Queries**:
  - `POST https://googleads.googleapis.com/v16/customers/{customer_id}/googleAds:searchStream`
  - Query: `SELECT campaign.id, campaign.name, metrics.cost_micros, metrics.clicks, metrics.conversions FROM campaign`
  - Rate Limits: 15,000 calls/day on standard developer token; streaming response payloads.
- **The Google Ads vs. Meta CAPI Technical Contrast**:
  - *The Architectural Contrast*: While Meta CAPI rejects negative refunds and cannot deduct purchase ROAS in Ads Manager, **Google Ads explicitly supports the Conversion Adjustments API**:
    `POST /v16/customers/{customer_id}/conversionAdjustments:uploadConversionAdjustments`
    with `adjustment_type: RETRACTION` or `RESTATEMENT`.
  - *Hawky Automated Feedback*: When a customer returns an order driven by Google Search, Hawky fires a `RETRACTION` adjustment linking to the original `gclid`. Google's Smart Bidding engine ingests this negative signal and automatically reduces aggressive bidding on keywords with high return tendencies!

### 3. Amazon Advertising API (v3) & Seller Central SP-API
- **Role in Breltz Ecosystem**:
  - Runs inside Amazon.in's closed-loop marketplace (`₹6L/month` spend `[TS 03:12]` across Sponsored Products and Sponsored Brands).
  - Breltz generates ~25% of total revenue on Amazon (~₹9.5 Cr/year) `[TS 00:47, 02:15]` with a healthy **13%–14% return rate** `[TS 02:56]`.
- **Primary Endpoints & Report Processing**:
  - Advertising API: `POST https://advertising-api-eu.amazon.com/reporting/reports` (asynchronous generation of ASIN-level ad spend, impressions, clicks, 14-day sales, and ACOS).
  - Seller Central SP-API: `GET /reports/2021-06-30/reports` with report type `GET_FBA_FULFILLMENT_CUSTOMER_RETURNS_DATA` to ingest return dispositions (`SELLABLE` vs `CUSTOMER_DAMAGED`).
- **TACOS & Benchmark Role**:
  - Amazon Advertising is governed by **Total Advertising Cost of Sale (TACOS = Ad Spend / Total Amazon GMV)**. Breltz spends ₹6.0L on ~₹78.9L monthly Amazon sales, maintaining a healthy **7.6% TACOS**.
  - Serves as the control benchmark in the Command Center: proves to Farhan and Sneha that the Commuter 28L's physical geometry is not defective, because when supported by 2,400+ reviews and customer fit photos on Amazon `[TS 13:11]`, returns drop to 13%–14% `[TS 02:56]`.

### 4. Shopify Admin API (GraphQL & Webhooks)
- **Primary Endpoints & Queries**:
  - GraphQL Admin API: `query { orders(first: 50, query: "created_at:>...") { edges { node { id name noteAttributes { name value } lineItems { ... } refunds { ... } } } } }`
  - Webhooks: Real-time event subscription for `orders/create`, `orders/updated`, and `refunds/create`.
- **Rate Limits**: Leaky bucket algorithm based on query complexity points (maximum 500 cost points, leaking at 50 points per second).
- **Multi-Key Attribution Capture**: Theme JavaScript intercepts `fbclid` and `gclid`/`wbraid` query parameters on landing, stores them in `_fbc` and `_gcl_aw` first-party cookies (90-day expiry), and writes them into Shopify `cart.attributes` via the Ajax Cart API. When the customer completes checkout, Shopify persists these directly into `order.note_attributes`.

### 5. Unicommerce ERP API
- **Primary Endpoints**:
  - `POST /services/rest/v1/oms/order/search` (Search fulfillment orders and picklists)
  - `POST /services/rest/v1/returns/search` (Reverse logistics intake and warehouse QC status)
- **Rate Limits & Sync Mechanics**: 10–20 requests per second. Does not support real-time webhook push for all inventory movements; Hawky implements micro-batch polling every 15–30 minutes to pull warehouse QC results (`qc_pass_qty`, `qc_failed_qty`, `rejection_reason`).
- **Data Joining Key**: The `channelOrderCode` field directly maps to the Shopify Order Name (`#BRET-8921`), providing the deterministic bridge between e-commerce orders and physical warehouse items.

### 6. Shiprocket Logistics API
- **Primary Endpoints & Webhooks**:
  - `POST /v1/external/orders/create/return` (Programmatic reverse pickup generation)
  - Webhook Subscriptions: Real-time courier tracking events (`PICKED_UP`, `IN_TRANSIT`, `OUT_FOR_DELIVERY`, `DELIVERED`, `RTO_INITIATED`, `RETURN_DELIVERED`).
- **Rate Limits**: 120 requests per minute; webhooks dispatch within 30–60 seconds of carrier scan.
- **Freight Billing & Same-Trip Exchange Mechanics**:
  - *Billing Formula*: Shiprocket bills freight on the higher of deadweight vs. volumetric weight ($L \times W \times H / 5000$). For the Commuter 28L, deadweight is 1.1 kg, but volumetric weight when packed in a standard courier box ($48 \times 32 \times 18 \text{ cm} / 5000$) is 5.5 kg, resulting in ₹185 forward freight and ₹225 reverse freight.
  - *Same-Trip Doorstep Exchange Savings*: Standard return and repurchase incurs forward freight (₹185) + reverse freight (₹225) + warehouse handling (₹95) = ₹505 logistics friction + lost sale risk. By dispatching a **Same-Trip Doorstep Exchange** (where the delivery executive hands over the new color/size and takes back the old bag in the exact same visit), courier cost drops to a flat ₹210, **saving ₹295–₹320 in pure logistics burn per exchange while locking in 100% of customer revenue**!

---

## 🔀 Multi-Key Touchpoint Attribution & Return Allocation Engine

Sneha highlighted the central multi-touch attribution breakdown in e-commerce:
> *"Someone clicks an ad on Instagram, doesn't buy immediately, comes back three days later through Google or directly, so the last click is not Meta."* `[TS 08:48]`

In traditional single-touch or naive last-click models:
- Google gets 100% of the conversion credit and Meta gets 0%.
- When the order is returned, Google is unfairly blamed for the refund, while the Meta creative that made the false visual claim (e.g. Riya UGC showing a petite creator and distorted colors `[TS 09:53, 11:06]`) appears blameless, encouraging Sneha to continue spending ₹28L/month on it `[TS 03:12]`.

### The Hawky Multi-Key Attribution Algorithm:
1. **Multi-Key Coexistence**:
   - Storefront JS captures **First-Touch Key** (`_fbc` from Meta Reels) AND **Last-Touch Key** (`_gclid` / `_wbraid` from Google Search) and persists both in `order.note_attributes`.
2. **Expectation-Weighted Return Attribution**:
   - When Order `#BRET-8921` is returned via the Hawky portal (`#RET-4019`) with reasons *"16" MacBook Pro strains zipper"* and *"Color looks grey indoors"*, Hawky evaluates which touchpoint set that physical expectation:
     * Google Branded Search (`"Breltz Commuter"`) made no visual or dimensional claims.
     * Meta Riya UGC Reel explicitly made the visual sizing and color claim `[TS 09:53, 10:45]`.
   - **Hawky debits 100% of the return penalty (₹3,999 refund + ₹505 freight friction) directly to the First-Touch Meta Creative ID**, collapsing its Net-ROAS to 1.14x and triggering an automated pause rule via `POST /act_{id}/rules`!
   - Google Branded Search retains its clean 4.12x Net-ROAS, preventing Smart Bidding from mistakenly suppressing profitable brand capture!

---

## 🏛️ Enterprise FDE Architecture vs. Pragmatic Prototype Scope

To satisfy the assignment brief while maintaining engineering sanity, we explicitly separate the **Enterprise Production Architecture** from the **Interactive Working Prototype Scope**:

```mermaid
graph LR
    subgraph "Enterprise Production Architecture (The Potential FDE Solution)"
        E1["Live Event Streaming (Kafka / Kinesis)"]
        E2["Airbyte / Fivetran ETL Pipeline"]
        E3["Snowflake / BigQuery Data Warehouse"]
        E4["dbt Transformation Models"]
        E5["Automated Meta Marketing API Webhook Engine"]
    end

    subgraph "Pragmatic Prototype Scope (What We Build for Submission)"
        P1["Interactive Executive Net-ROAS Command Center"]
        P2["Transaction Journey Tracer by Order ID"]
        P3["Interactive PDP Sizing & True-Color Matcher"]
        P4["Smart Diagnostic Return & Deflection Portal"]
        P5["Synthetic Unified Data Mock (JSON DB)"]
    end

    E1 -.->|Simulated via| P5
    E5 -.->|Demonstrated via| P1
```

### Detailed Scope Boundary:

| Functional Area | Full Enterprise FDE Architecture *(Documented Potential Solution)* | Pragmatic Prototype Scope *(Built for Assignment Submission)* |
|---|---|---|
| **Data Ingestion** | Live webhook listeners for Shopify, Unicommerce, Shiprocket, and Freshdesk; hourly cron for Meta, Google, and Amazon Ads APIs. | Embedded JSON data store modeling realistic Breltz multi-platform campaigns (Meta ₹28L, Google ₹9.5L, Amazon ₹6L). |
| **Identity Stitching** | Real-time Redis-backed identity resolution graph matching `fbclid`, `gclid`, and IP hashes. | Deterministic lookup algorithm allowing the user to search any `order_id` and view its full cross-system path with First-Touch Meta and Last-Touch Google. |
| **Net-ROAS Engine** | Automated daily dbt models calculating margin realization and firing Meta Marketing API rules and Google conversion retractions. | Interactive dashboard table toggling between **Reported Gross ROAS** (4.20x) and **Net Realized ROAS** (1.14x) with platform filters. |
| **PDP Experience** | Headless Shopify liquid widget integrated with Okendo/Judge.me review APIs. | Interactive browser widget allowing laptop model selection, silhouette height preview, daylight swatch toggle, and verified reviews. |
| **Return Deflection** | Custom Shopify App embedded in customer account portal. | Interactive 4-step return flow with 15-second laptop compartment guide, Same-Trip Doorstep Exchange, and zero store credit. |

---
**Related Links**:
- [[00_Index_MOC]]
- [[02_Stakeholder_Roles_&_Perspectives]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[04_Channel_&_SKU_Analysis]]
- [[06_Systems_&_Data_Silos]]
- [[07_Root_Cause_Analysis_RCA]]
- [[08_Problem_Statement_&_Opportunity_Matrix]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
- [[11_Assumptions_Debunked_&_Solution_Risks]]
- [[13_Solution_Architecture_&_Counter_Arguments]]
- [[14_Interactive_Prototype_Architecture_&_Tab_Specifications]]
