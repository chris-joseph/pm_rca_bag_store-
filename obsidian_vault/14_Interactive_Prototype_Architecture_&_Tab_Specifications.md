---
title: "14. Interactive Prototype Architecture, Tab Specifications & Business-Technical Alignment"
type: "technical-specification"
tags: [prototype, command-center, storefront-pdp, returns-portal, loop-returns, net-roas, same-trip-exchange, architecture]
status: "approved"
stakeholders: ["Aditya Menon", "Sneha Kulkarni", "Farhan Qureshi", "Pooja Iyer", "Karan Bhatia", "Meera Nair"]
source_transcript: "Discovery_Call_Transcript_26Nov.txt"
prototype_file: "prototype/index.html"
---

# 14. Interactive Prototype Architecture, Tab Specifications & Business-Technical Alignment

This document serves as the master engineering and operational blueprint for the **Hawky × Breltz Interactive Working Prototype** (`prototype/index.html`). It translates the business breakdown, stakeholder conflicts, and root causes identified during the discovery call into three fully interactive software views.

For each of the three prototype tabs, this specification establishes:
1. **Purpose & User Personas**: Why the view exists and who relies on it.
2. **UI Implementation Details**: Design system, visual components, interaction patterns, and states.
3. **Technical Architecture & Data Specifications**: API endpoints, schemas, joining keys, rate limits, latency, webhooks, and client/server-side mechanics.
4. **Business & Unit Economics**: Quantitative impact on contribution margins, courier logistics billing, and marketing efficiency.
5. **Transcript Problem-Solution Tie-Back**: Explicit mapping back to discovery call dilemmas with verified timestamps (`[TS MM:SS]`).

---

## 🧭 Executive Architecture Blueprint & Cross-Tab Data Flywheel

The prototype is architected as an interconnected, closed-loop revenue intelligence system where each tab directly feeds and optimizes the others:

```mermaid
flowchart TD
    subgraph Tab2["Tab 2: Breltz.com D2C Storefront (PDP)"]
        T2_1["Fabric Ambient Light Switcher (5500K / 4000K / 3000K) [TS 11:06]"]
        T2_2["Interactive Laptop Fit Finder (14\" / 15.6\" / 16\" Snug / Gaming) [TS 10:31]"]
        T2_3["Model Height Scale Visualizer (5'2\" / 5'8\" / 6'0\") [TS 09:53, 10:45]"]
        T2_4["Amazon-Style Verified Reviews Wall & Fit Uploader (+₹200 Voucher) [TS 13:11]"]
    end

    subgraph Tab3["Tab 3: Returns & Exchanges Resolution Portal"]
        T3_1["Order Lookup & Item Isolation (#BRET-8921 Sage Green) [TS 16:38]"]
        T3_2["5-Cluster 2-Tier Cascading Diagnostic Taxonomy [TS 05:14]"]
        T3_3["Contextual In-Line Micro-Tips (15s Gusset Webbing Adjustment) [TS 15:57]"]
        T3_4["Hero Resolution: 🔄 Same-Trip Doorstep Exchange (Free Single-Visit Swap) [TS 07:27]"]
        T3_5["Alternative: 100% Clean Bank Refund (Direct to Source, Zero Credit Traps)"]
    end

    subgraph Tab1["Tab 1: Hawky Command Center (Light BI Analytics)"]
        T1_1["Executive GA4 Scorecards (Net Realized GMV ₹84.1L, Net ROAS 1.82x) [TS 01:39, 15:19]"]
        T1_2["Mixpanel Revenue Retention Funnel (Gross ₹1.57Cr -> Net ₹84.1L) [TS 02:07]"]
        T1_3["Tableau Attribution Matrix (Riya UGC 4.2x Gross vs 1.14x Net Bleed) [TS 09:35, 14:44]"]
        T1_4["Automated Meta API Pause Rule Trigger (POST /act_{id}/rules) [TS 16:25]"]
        T1_5["Audience Suppression Engine (POST /{aud_id}/users for Serial Returners) [TS 11:50]"]
        T1_6["Single-Order Investigation Dossier (#BRET-8921 6-Platform Trace) [TS 07:55, 08:02]"]
        T1_7["Live Multi-API Webhook Telemetry Feed (Shopify, Meta, Unicommerce, Shiprocket)"]
    end

    Tab2 -->|Prevents Pre-Purchase Expectation Distortion| Tab3
    Tab3 -->|Doorstep Swap Preserves GMV & Logs Granular Diagnostics| Tab1
    Tab1 -->|Automated Pause Rules & Audience Exclusion Prevent Ad Waste| Tab2

    style Tab1 fill:#f8fafc,stroke:#0284c7,stroke-width:2px
    style Tab2 fill:#ffffff,stroke:#059669,stroke-width:2px
    style Tab3 fill:#ffffff,stroke:#d97706,stroke-width:2px
```

---

## 📊 Tab 1: Hawky Operations & Performance Command Center (`#view-command-center`)

### 1. Purpose & User Personas
The **Hawky Command Center** dismantles the four-tab operational silo (`[TS 08:02]`) by uniting marketing spend, e-commerce orders, ERP warehouse fulfillment, and 3PL courier tracking into a single source of truth.

- **Primary Users & Personas**:
  - **Aditya Menon (CEO)**: Tracks high-level margin recovery progress toward the **≥ 18% contribution margin OKR** (`[TS 01:39, 15:19]`), monitoring daily net retained revenue vs. gross marketing spend.
  - **Sneha Kulkarni (Head of Growth)**: Audits creative performance on a **True Net-ROAS** basis, identifying misleading ad assets (like Riya UGC) that inflate top-of-funnel traffic but bleed profits in returns (`[TS 09:35, 14:44]`).
  - **Farhan Qureshi (COO / Operations)**: Monitors reverse logistics volume, stranded transit inventory (`[TS 07:27]`), warehouse intake QC grades (`[TS 06:56]`), and exchange fulfillment velocity.

### 2. UI Implementation Details
- **Design Aesthetic**: Modern, light business intelligence dashboard inspired by **Google Analytics 4, Amplitude, Mixpanel, and Tableau**.
  - Background: Crisp off-white canvas (`#f8fafc`), clean white metric cards (`#ffffff`), and subtle slate borders (`#e2e8f0`).
  - Typography: Inter for data labels and headings; JetBrains Mono for monetary values, identifiers, and delta pills.
- **Top Header & Segment Controls**:
  - Segment Filter: `All D2C Web Sessions`, `Meta Reels Traffic (Riya UGC)`, `Multi-Item Shoppers (Bracket Cohort)`, `COD Cohort (35% Volume)`.
  - Date Window: `Nov 1 – Nov 28, 2026 (vs. Prior 28 Days)`, `Diwali Peak (Oct 15 – Nov 5, 2026)`, `Full Financial Year YTD (FY26)`.
  - Channel Selector: `Shopify Web (55% Share)`, `Omnichannel Blended`, `Amazon India (25% Share)`, `Myntra (12% Share)`.
  - Interactive Action Controls:
    * `Enforce Net ROAS Floor (< 1.80x)`: Triggers automated ad-pausing simulation via toast notification.
    * `Push 412 Hashes to Meta CAPI`: Simulates audience suppression for chronic bracketing shoppers.
- **Platform Health Status Strip**: Displays live operational connectivity and sync latencies:
  - *Shopify Admin*: `GraphQL Rate: 500 cost pts/s` | `Webhooks: Active`
  - *Meta Conversions API (CAPI)*: `200 req/hr` | `Latency: 24h SKAN`
  - *Unicommerce ERP*: `Status: Polling (15m)` | `Dispatches: Synced`
  - *Shiprocket 3PL*: `Status: Live (30s)` | `AWB Webhooks: Active`
- **GA4-Style Executive Metric Scorecards & API Inspector**:
  - `Total Ad Spend`: **₹46.2 Lakhs** (`▲ +12.4% vs prior period` across Meta ₹28L, Google ₹9.5L, Amazon ₹6L `[TS 03:12]`). **Interactive Click**: Opens the **Ad Platform API Spend Inspector Modal** revealing raw JSON telemetry from Meta Graph API, Google Ads GAQL `searchStream`, and Amazon Advertising API v3.
  - `Net Realized GMV`: **₹84,12,400** (`▲ +40.2% YoY` vs Gross ₹1.57 Cr)
  - `Blended Net ROAS`: **1.82x** (`▼ -46.5% Net Drag` vs 3.40x Gross Reported ROAS)
  - `Reverse Logistics Drag`: **₹18.42 Lakhs** (`4,605 Units Returned / In-Transit`)
  - `Doorstep Exchange Save Rate`: **64.2%** (`₹11.8L GMV Preserved`)
- **Mixpanel-Style Revenue Retention Funnel**:
  - Stage 1: `Gross Orders Placed` (₹1,56,80,000 / 3,925 orders)
  - Stage 2: `Net Orders Dispatched & Delivered` (₹1,48,20,000 / 3,710 orders / 94.5% fulfillment)
  - Stage 3: `Return & RTO Volume Deducted` (-₹46,20,000 / 1,155 units / 31.1% return rate)
  - Stage 4: `Same-Trip Doorstep Exchanges Retained` (+₹11,79,705 / 295 orders preserved)
  - Stage 5: `True Realized Net Revenue` (**₹84,12,400** / 53.6% net revenue realization)
- **Tableau / Amplitude Sub-Navigation Tabs**:
  - *Sub-Tab 1: Attribution & Net-ROAS Matrix (`#bi-sub-ledger`)*: Multi-platform performance matrix with network filter pills (`All Platforms`, `Meta Marketing API`, `Google Ads API`, `Amazon Ads API`), contrasting Reported Gross ROAS vs. True Net ROAS with return progress bars, ad-pause triggers, and Google conversion retraction triggers.
  - *Sub-Tab 2: Single-Order Investigation Dossier (`#bi-sub-trace`)*: Searchable audit trail by `order_id` (`#BRET-8921`) displaying the **Multi-Key Touchpoint**: First-Touch Meta click (`_fbc` via Instagram Reels Riya UGC) + Last-Touch Google click (`_gclid` via Branded Search), showing how Hawky debits the return penalty to Meta because Riya UGC set the false sizing expectation `[TS 08:48, 09:53]`.
  - *Sub-Tab 3: Live API Webhook Telemetry Stream (`#bi-sub-webhooks`)*: Real-time event log with colorized JSON payloads.

### 3. Technical Architecture & Data Specifications
- **Multi-Key Data Ingestion & Identity Stitching Pipeline**:
  - Master Multi-Key Chain: First-Touch Click (`fbclid` $\rightarrow$ `_fbc`) + Last-Touch Click (`gclid` $\rightarrow$ `_gcl_aw` / `_wbraid`) $\rightarrow$ Shopify `cart.attributes` $\rightarrow$ `shopify_order_id` (`#BRET-8921`) $\rightarrow$ `channelOrderCode` (Unicommerce Sales Order `#SO-8921-BLR`) $\rightarrow$ `forward_awb` (`#DEL-9912048` - Shiprocket) $\rightarrow$ `return_id` (`#RET-4019` - Loop) $\rightarrow$ `reverse_awb` (`#BD-REV-1102` - Shiprocket) $\rightarrow$ `qc_grade` ("Grade A" in Unicommerce).
- **Meta Marketing API & Conversions API (CAPI) Integration**:
  - Endpoints: `POST /v19.0/{ad_account_id}/events`, `GET /v19.0/act_{id}/insights`, `POST /v19.0/{ad_id}`, `POST /v19.0/{aud_id}/users`.
  - Rate Limits: 200 requests/hour per user per ad account; batch size up to 1,000 events/call.
  - Latency: 24–48 hour attribution window delay for Apple iOS SKAdNetwork (SKAN) postbacks; 48-hour event deduplication window.
  - **The "CAPI Refund Fallacy" & Hawky Resolution**:
    * *The Problem*: Meta CAPI does not support negative transaction values or refund events to retroactively reduce ROAS in Ads Manager.
    * *Hawky Solution*: Hawky ingests raw spend via the Insights API, calculates True Net-ROAS externally in PostgreSQL/Snowflake, and executes automated pause rules via `POST /v19.0/{ad_id} {"status":"PAUSED"}` when Net-ROAS drops below 2.2x.
- **Google Ads API (v16+) & Conversion Adjustments Integration**:
  - Endpoints: `POST https://googleads.googleapis.com/v16/customers/{customer_id}/googleAds:searchStream` (GAQL query) and `POST https://googleads.googleapis.com/v16/customers/{customer_id}/conversionAdjustments:uploadConversionAdjustments`.
  - Rate Limits: 15,000 requests/day on standard token.
  - Technical Contrast: Google Ads **supports negative conversion adjustments (`RETRACTION` / `RESTATEMENT`)** on `gclid`, enabling Hawky to programmatically feed returned order values back into Google Smart Bidding to depress bids on high-return keywords.
- **Amazon Advertising API (v3) & SP-API Integration**:
  - Endpoints: `POST https://advertising-api-eu.amazon.com/reporting/reports` (asynchronous report generation) and SP-API `GET_FBA_FULFILLMENT_CUSTOMER_RETURNS_DATA`.
  - Closed-loop marketplace ad tracking governed by **TACOS (Total ACOS = 7.6%)** against Amazon.in GMV (~₹78.9L/mo), serving as the control benchmark (`13%–14% return rate` `[TS 02:56]`).
- **Shopify Admin API & Webhook Specifications**:
  - Query Cost Budget: GraphQL Admin API uses a leaky bucket rate limit (500 cost points max, leaking 50 points/second).
  - Webhooks: Real-time subscriptions for `orders/create`, `orders/updated`, and `refunds/create`.
  - Multi-Key Attribution Storage: Theme JavaScript captures `fbclid` and `gclid`/`wbraid` from URL query parameters, sets HTTP-only 1st-party cookies `_fbc` and `_gcl_aw` (90-day expiry), and writes them into `cart.attributes`, which Shopify maps directly into `order.note_attributes`.
- **Unicommerce ERP API Integration**:
  - Endpoints: `POST /services/rest/v1/oms/order/search`, `POST /services/rest/v1/returns/search`.
  - Sync Mechanics: 15–30 minute micro-batch polling to ingest reverse QC intake grades (`qc_pass_qty`, `qc_failed_qty`, `rejection_reason`).
- **Shiprocket Logistics API Integration**:
  - Endpoints: `POST /v1/external/orders/create/return`, webhook subscriptions for courier status updates (`PICKED_UP`, `IN_TRANSIT`, `DELIVERED`, `RETURN_DELIVERED`).
  - Rate Limits: 120 reqs/minute. Webhooks fire within 30–60 seconds of carrier scan.

### 4. Business & Unit Economics
- **Gross ROAS vs. Net ROAS Reality (The Riya UGC Creative)**:
  - Spend: **₹9,80,000**
  - Gross Sales Reported: **₹41,16,000** (Reported Gross ROAS: **4.20x** `[TS 09:35]`)
  - Return Volume: **398 units** (Return Rate: **38.6%**)
  - Direct Return Shipping & Handling Friction: **₹8,92,400** (Forward ₹185 + Reverse ₹225 + Warehouse ₹95 per return `[TS 07:27]`)
  - Retained Net GMV: **₹11,17,200**
  - **True Realized Net-ROAS**: **1.14x** (Massive cash-bleed well below Breltz's 2.2x break-even requirement!)
- **Economic Recovery from Hawky Intervention**:
  - Halting Riya UGC ad spend saves **~₹45,000/day** in wasted marketing burn.
  - Reallocating budget to high Net-ROAS creatives (e.g. *16" Carousel*: 3.10x Net ROAS, 11.2% returns) restores blended contribution margin by **+450 bps** toward the 18% target `[TS 15:19]`.

### 5. Transcript Problem-Solution Tie-Back
- `[TS 08:02 - Farhan]`: *"You'd need four tabs open... nobody has joined the two."* $\rightarrow$ Resolved by the Command Center unifying Shopify, Meta, Unicommerce, and Shiprocket onto a single canvas.
- `[TS 08:48 - Sneha]`: *"In Shopify, only about 40% of orders have a UTM campaign attached... 60% is direct or untracked."* $\rightarrow$ Resolved by Hawky's 4-tier identity waterfall expanding attribution coverage to >85%.
- `[TS 09:35, 14:44 - Sneha]`: *"We're scaling spend on ads that have a 5x ROAS in Ads Manager... nobody has joined the two."* $\rightarrow$ Resolved by the Tableau Net-ROAS matrix and automated pause rules.
- `[TS 07:55 - Meera]`: *"Like, if I wanted to see a single order, from the ad click to the return, where would I look?"* $\rightarrow$ Resolved by the Single-Order Investigation Dossier (`#BRET-8921`).

---

## 🎒 Tab 2: Breltz.com D2C Storefront — Product Detail Page (`#view-storefront`)

### 1. Purpose & User Personas
The **Breltz.com Storefront (PDP)** eliminates the pre-purchase information asymmetry that causes 75%–80% of returns to arrive back at the warehouse in pristine Grade A condition (`[TS 06:56]`).

- **Primary Users & Personas**:
  - **Prospective D2C Bag Buyers**: Commuters, students, and professionals arriving from Instagram/Facebook ads needing clear verification of laptop sleeve compatibility, true fabric color, and bag dimensions on their body frame.
  - **Sneha Kulkarni (Growth)**: Needs high-converting landing pages that accurately set customer expectations without tanking conversion rates.

### 2. UI Implementation Details
- **Design Aesthetic**: Premium travel and commuter bag D2C storefront modeled after **Bellroy, Mokobara, Peak Design, and Nomatic**.
  - Dual-column desktop layout (Sticky interactive product canvas on left; configuration and checkout stack on right).
- **Ambient Fabric Lighting Simulation Switcher**:
  - Interactive radio pills allowing shoppers to view the bag under 3 distinct real-world lighting environments:
    * `5500K Natural Daylight`: Simulates outdoor overcast daylight; shows Sage Green as a rich, earthy moss green and Dusty Rose as a vibrant warm rose.
    * `4000K Office Fluorescent`: Simulates standard office ceiling lighting; displays how Sage Green shifts to a muted slate-grey and Dusty Rose takes on a subtle mauve hue (`[TS 11:06, 11:20]`).
    * `3000K Indoor Warm / Golden Hour`: Simulates home incandescent lighting; shows deeper warm tones.
  - Educational Micro-Copy: *"Fabric color naturally adapts to ambient light. Toggle above to preview in your work environment."*
- **Interactive Laptop Fit Finder**:
  - Four quick-select device presets:
    * `14" MacBook Pro`: *"Spacious fit with 45mm vertical clearance. Ideal for charger + notebook."*
    * `15.6" ThinkPad`: *"Tailored fit. Bag closes cleanly with 20mm clearance. Official spec ceiling."* `[TS 10:31]`
    * `16" MacBook Pro`: *"Snug fit (35.8 × 24.6 cm). Corners sit flush with zipper track. Loosen bottom gusset webbing by 15mm for a smooth glide."* `[TS 10:31, 15:57]`
    * `16" Bulky Gaming Laptop (>24mm)`: Highlighting warning box: *"⚠️ Heavy gaming laptops exceed the 24mm sleeve depth and will strain zipper teeth. We strongly recommend The Voyager 35L instead."*
- **Model Height Scale Visualizer**:
  - Torso proportion slider with 3 body frames:
    * `5'2" (157 cm) — Petite Frame`: Displays the bag covering 68% of the back, debunking the illusion from petite creator UGC where the bag appeared cavernous (`[TS 09:53, 10:45]`).
    * `5'8" (173 cm) — Average Frame`: Shows standard commuter coverage (52% back coverage).
    * `6'0" (183 cm) — Tall Frame`: Shows compact urban carry (42% back coverage).
- **Amazon-Style Verified Customer Reviews Wall**:
  - Social proof benchmarked against Amazon's 2,400+ reviews (`[TS 13:11]`):
    * 4.8 / 5.0 Star Rating across 2,410 verified buyers.
    * Interactive Device Filter Chips: `All (2,410)`, `16" MacBook Pro (418)`, `15.6" ThinkPad (692)`, `14" Laptops (884)`.
    * Review Cards: Display verified purchase badge, reviewer body height (`5'9"`), verified device tag (`MacBook Pro 16" M2`), lighting condition (`Office Fluorescent`), and real-life fit comments.
  - Review Incentive Action: *"Upload Device Fit Photo (+₹200 Voucher)"* prompting buyers to submit photo proof of their laptop fit in exchange for a ₹200 Breltz accessory voucher.

### 3. Technical Architecture & Data Specifications
- **Client-Side Rendering Engine**:
  - Canvas lighting simulation powered by CSS filter transforms (`sepia()`, `hue-rotate()`, `brightness()`, `contrast()`) tied to SVG product artwork, providing instant 60 FPS transitions without requiring heavy image downloads.
  - Sizing validation engine evaluating device dimensions ($L \times W \times H \text{ mm}$) against internal compartment dimensions ($380 \times 265 \times 28 \text{ mm}$).
- **Performance & Core Web Vitals Optimization**:
  - Lightweight vector SVG rendering ensures total hero assets remain under **120 KB**, preserving sub-1.8s Largest Contentful Paint (LCP) on mobile 4G networks.
  - Customer review images served in next-gen WebP format with `loading="lazy"` attributes.
- **Review System JSON Schema (`/api/reviews/fit-filter`)**:
  ```json
  {
    "review_id": "rev_89102",
    "customer_name": "Vikram S.",
    "device_model": "Apple MacBook Pro 16\" (M2 Max)",
    "device_dimensions_mm": [355.7, 248.1, 16.8],
    "reviewer_height_cm": 178,
    "rating": 5,
    "fit_feedback": "Zips snug around top corners. Loosened bottom webbing as instructed and it glides perfectly.",
    "verified_lighting_context": "Office 4000K",
    "photo_url": "https://cdn.breltz.com/reviews/rev_89102_fit.webp"
  }
  ```

### 4. Business & Unit Economics
- **Pre-Purchase Friction vs. Return Avoidance**:
  - Breltz currently sells the Commuter 28L v2 for **₹3,999**.
  - A customer return destroys **₹505 in deadweight cost** (Forward shipping ₹185 + Reverse shipping ₹225 + Packaging/handling ₹95 `[TS 07:27]`), plus risks a 40% markdown salvage loss (₹1,600) if scratched `[TS 07:27]`.
  - Guiding 16" laptop owners to loosen the gusset or upsell to the Voyager 35L (+₹499) eliminates the return cycle entirely, driving website return rates from **22% toward the Amazon benchmark of 13%–14%** (`[TS 02:56, 13:11]`).
  - This 800 bps return reduction recovers **~₹3.04 Cr in annual gross merchandise value (GMV)**.

### 5. Transcript Problem-Solution Tie-Back
- `[TS 10:31 - Farhan]`: *"It goes in, but it's tight. The zip strains a bit... officially 15.6"* $\rightarrow$ Solved by the Interactive Laptop Fit Finder explicitly setting 16" expectations and providing gusset adjustment guidance.
- `[TS 11:06, 11:20 - Pooja]`: *"Customers say the Sage Green looks grey when it arrives... Dusty Rose looks brownish."* $\rightarrow$ Solved by the 5500K vs 4000K Ambient Lighting Simulation showing true indoor appearance.
- `[TS 09:53, 10:45 - Sneha, Farhan]`: *"Riya was carrying a 13-inch MacBook Air... and she's quite petite, maybe 5'1"?"* $\rightarrow$ Solved by the Model Height Scale Visualizer showing bag proportions across petite, average, and tall frames.
- `[TS 13:11 - Sneha]`: *"Amazon product page has like 2,400 reviews... customer photos, someone showing a 15-inch laptop inside."* $\rightarrow$ Replicated on `breltz.com` via the verified device-filtered reviews wall.

---

## 🔄 Tab 3: Returns & Exchanges Resolution Portal (`#view-return-portal`)

### 1. Purpose & User Personas
The **Returns & Exchanges Resolution Portal** transforms Breltz's return workflow from a passive reverse shipping generator into a proactive revenue-preservation and root-cause diagnostic engine.

- **Primary Users & Personas**:
  - **Returning Customers**: Seeking a quick, transparent resolution for a bag that did not meet expectations, without friction or forced voucher lock-in.
  - **Pooja Iyer (Customer Experience Lead)**: Requires granular diagnostic intelligence to replace unhelpful generic complaints (`[TS 05:14]`).
  - **Farhan Qureshi (COO / Logistics)**: Needs to minimize reverse freight costs (₹140–180 `[TS 07:27]`) and avoid having inventory stranded in transit for 8–10 days (`[TS 07:27]`).

### 2. UI Implementation Details
- **Design Aesthetic**: Enterprise reverse logistics portal modeled after **Loop Returns, Happy Returns, and Narvar**.
  - 4-step progressive disclosure wizard: `Lookup` $\rightarrow$ `Item Select` $\rightarrow$ `Diagnostic Reason` $\rightarrow$ `Resolution`.
- **Step 1: Order Lookup**:
  - Input fields: Order Number (`#BRET-8921`) and Customer Email / Phone (`priya.s@gmail.com`).
- **Step 2: Item Selection & Bracketing Detection**:
  - Line Item Cards displaying order contents:
    * `The Commuter 30 — Sage Green` (Selected for Return)
    * `The Commuter 30 — Dusty Rose` (Tagged: *"Keeping This Item"* — triggers color bracketing tag `[TS 11:50]`).
- **Step 3: 5-Cluster 2-Tier Cascading Diagnostic Taxonomy**:
  - **Primary Category Dropdown**:
    1. `Sizing & Laptop Compatibility`
    2. `Color, Material & Visual Appearance`
    3. `Multi-Item Ordering (Bracketing)`
    4. `Ergonomics, Layout & Carry Comfort`
    5. `Product Flaw, Transit Damage or Incorrect Item`
  - **Dynamic Sub-Reason Dropdown (Cascades based on Primary selection)**:
    * *Under Sizing*: `16" MacBook Pro upper corners strain against zipper`, `Main compartment too tight for lunchbox + tech`, `Bag looks disproportionately large on my torso`, `Shoulder straps feel too wide/stiff`.
    * *Under Color*: `Fabric appears different indoors than in video ad (looks grey)`, `Fabric texture/sheen differs from expectation`, `Color does not complement my daily office attire`.
    * *Under Bracketing*: `Ordered 2 colors to compare in person (keeping Dusty Rose, returning Sage Green)`, `Ordered 2 sizes to evaluate internal capacity`.
    * *Under Ergonomics*: `Tech organizer pocket layout doesn't fit my cables/mouse`, `Side water bottle pocket is too snug for 1L bottle`, `Loaded bag pulls backward off shoulders`.
    * *Under Flaw*: `Stiff or sticking zipper track`, `Loose stitching thread on shoulder strap`, `Courier box arrived crushed/torn`, `Received incorrect color or variant`.
- **Contextual In-Line Micro-Tips**:
  - Selecting *Sizing & Laptop Compatibility* immediately reveals an interactive tip container:
    * *"💡 15-Second Gusset Adjustment: Loosen the two lower webbing adjusters by 15mm to drop the base gusset. This adds ~18mm vertical clearance, allowing 16-inch laptops to zip smoothly without corner strain."* `[TS 15:57]`
- **Verified Photo Upload Dropzone**:
  - Drag-and-drop zone with camera capture integration, requiring photo upload for cosmetic or fit grievances.
- **Step 4: Resolution Decision — Same-Trip Doorstep Exchange vs. Bank Refund**:
  - **Hero Option — 🔄 Same-Trip Doorstep Exchange (Free Single-Visit Swap)**:
    * Highlighting badge: `★ 64% of Commuters Choose This • Zero Reverse Shipping Fees`
    * Replacement Variant Selector:
      - `The Commuter 30 — Obsidian Black (Classic Carbon Charcoal)`
      - `The Commuter 30 — Dusty Rose (Earthy Mauve)`
      - `The Voyager 35L — Obsidian Black (Dedicated 16"+ Laptop Capacity) [+₹499]`
    * Operational Mechanics: Delivery executive handovers the replacement bag and collects the return in the **exact same single trip**.
  - **Alternative Option — Standard Bank Refund**:
    * Clean, direct-to-source refund to original UPI / Credit Card upon warehouse QC inspection.
    * **Zero store credit or wallet voucher traps**, maintaining complete brand trust.

### 3. Technical Architecture & Data Specifications
- **Cascading State Machine (`ReturnWizardEngine`)**:
  - Pure JavaScript reactive controller dynamically mutating DOM sub-select trees, validating required fields, and generating telemetry payloads.
- **Programmatic Courier Dispatch (Shiprocket API)**:
  - When *Same-Trip Doorstep Exchange* is selected:
    * Hawky executes `POST /v1/external/orders/create/return` paired with `POST /v1/external/orders/create/adhoc` specifying carrier service type `EXCHANGE_DOORSTEP`.
    * Generates a single unified courier manifest linking `exchange_forward_awb` and `exchange_reverse_awb` to the same delivery executive run-sheet.
- **Data Payload Contract (`/api/returns/submit`)**:
  ```json
  {
    "order_id": "#BRET-8921",
    "customer_id": "cust_40912",
    "item_sku": "COMMUTER-30-SAGE",
    "primary_reason_cluster": "COLOR_LIGHT_SHIFT",
    "sub_reason_code": "INDOOR_LIGHT_GREY_SHIFT",
    "customer_free_text": "Looks olive in ad video but looks dull grey in my office fluorescent light.",
    "resolution_type": "SAME_TRIP_EXCHANGE",
    "exchange_replacement_sku": "COMMUTER-30-BLK",
    "reverse_logistics": {
      "carrier": "Blue Dart",
      "service_type": "DOORSTEP_SWAP",
      "scheduled_pickup_timestamp": "2026-11-30T10:00:00Z"
    }
  }
  ```

### 4. Business & Unit Economics
- **Logistics Cost Breakdown: Standard Return vs. Doorstep Exchange**:
  - *Standard Customer Return Cycle*:
    * Forward Shipping: **₹185**
    * Reverse Shipping: **₹225** `[TS 07:27]`
    * Warehouse QC & Repackaging: **₹95** `[TS 07:27]`
    * Total Logistics Friction: **₹505**
    * Net Financial Outcome: **-₹505 cash loss + ₹3,999 gross revenue erased**.
  - *Same-Trip Doorstep Exchange*:
    * Combined Courier Visit (Deliver + Collect): **₹210 flat**
    * Warehouse Restock Handling: **₹45** (replacement already packaged)
    * Total Logistics Friction: **₹255**
    * Net Financial Outcome: **Saves ₹250–₹320 in logistics waste AND preserves the full ₹3,999 GMV on Breltz's balance sheet**!
- **Macro Business Impact**:
  - At 295 monthly exchanges (64.2% exchange save rate), Doorstep Swap preserves **₹11.8 Lakhs in monthly revenue** and saves **~₹94,400 in direct courier costs**.

### 5. Transcript Problem-Solution Tie-Back
- `[TS 05:14 - Pooja]`: *"Return form only has five options... more than half pick 'Didn't like the product'... qualitative voice is completely lost."* $\rightarrow$ Solved by the 5-cluster 2-tier cascading taxonomy and free-text capture.
- `[TS 07:27 - Farhan]`: *"Reverse pickup costs us ₹140 to ₹180... takes 8 to 10 days to reach Gurgaon... 300 units stranded in transit."* $\rightarrow$ Solved by Same-Trip Doorstep Exchange cutting courier friction to ₹210 and eliminating double transit latency.
- `[TS 06:56 - Farhan]`: *"75% to 80% are Grade A... in perfectly good condition."* $\rightarrow$ Proves that returns stem from expectation mismatches, justifying exchange over cash refunds.
- `[TS 11:50 - Sneha]`: *"Customers order Sage Green and Dusty Rose together, keep one, return the other."* $\rightarrow$ Handled by item-level selection detecting color bracketing and prompting immediate doorstep swaps.
- `[TS 15:57 - Pooja]`: *"The 16-inch fits if you slide it in at an angle and pull the gusset."* $\rightarrow$ Integrated as a contextual in-line micro-tip directly inside the return flow.

---

## 🏛️ Master Prototype Specifications & Alignment Matrix

| Specification Dimension | Tab 1: Hawky Command Center (`#view-command-center`) | Tab 2: Breltz.com Storefront PDP (`#view-storefront`) | Tab 3: Returns & Exchanges Portal (`#view-return-portal`) |
|---|---|---|---|
| **Primary Persona** | Aditya (CEO), Sneha (Growth), Farhan (COO) | Prospective D2C Web Shopper, Sneha (Growth) | Returning Customer, Pooja (CX), Farhan (Ops) |
| **Operational Goal** | Real-time Net-ROAS visibility & automated marketing governance | Pre-purchase expectation alignment & sizing clarity | Margin-preserving return deflection & diagnostic capture |
| **Aesthetic Framework** | Light BI Analytics (GA4 / Amplitude / Mixpanel / Tableau) | Premium D2C Bag E-Commerce (Bellroy / Mokobara / Peak Design) | Enterprise Reverse Logistics Wizard (Loop Returns / Happy Returns) |
| **Core Interactive Features** | Segment/date filters, Gross vs Net ROAS toggle, single-order tracer, auto-pause rule trigger, audience suppression push | 5500K/4000K/3000K light switcher, laptop fit slider, height scale frame visualizer, verified review gallery | 4-step wizard, 5-cluster cascading taxonomy, gusset adjustment tip, photo upload, Same-Trip Exchange modal |
| **Data Sources & APIs** | Meta CAPI, Shopify Admin GraphQL, Unicommerce ERP, Shiprocket | Client-side Canvas CSS engine, Product Catalog PIM, Review DB | Shiprocket Reverse API, Loop State Machine, Shopify Order API |
| **Key Joining Identifier** | `fbclid` $\rightarrow$ `_fbc` $\rightarrow$ `order_id` $\rightarrow$ `channelOrderCode` $\rightarrow$ `awb` | Product SKU (`COMMUTER-30-SAGE`), Device Dimensions | `order_id` (`#BRET-8921`), `return_id` (`#RET-4019`), `reverse_awb` |
| **Business Metric Moved** | Contribution Margin (**9% $\rightarrow$ ≥ 18%** `[TS 01:39, 15:19]`) | Website Return Rate (**22% $\rightarrow$ < 12%** `[TS 02:56, 15:19]`) | Exchange Save Rate (**64.2%**); Logistics Savings (**₹320/unit**) |
| **Transcript Dilemma Solved** | Four tabs open `[TS 08:02]`; 5x ROAS illusion `[TS 09:35, 14:44]` | 16" zip strain `[TS 10:31]`; Sage looks grey indoors `[TS 11:06]` | Generic dropdowns `[TS 05:14]`; ₹180 reverse shipping bleed `[TS 07:27]` |

---

## 🔗 Bidirectional Vault Knowledge Links
- [[00_Index_MOC]] — Vault Master Index & Navigation Map
- [[01_Company_&_Business_Overview]] — Breltz business model and omnichannel revenue share
- [[02_Stakeholder_Roles_&_Perspectives]] — Aditya, Sneha, Farhan, and Pooja's stated perspectives
- [[03_Financial_&_Unit_Economics_Breakdown]] — Margin waterfall (22% to 9%) and reverse shipping bleed
- [[04_Channel_&_SKU_Analysis]] — Channel return rates (Amazon 13% vs Web 22%) and Commuter 28L v2 spotlight
- [[06_Systems_&_Data_Silos]] — Technical architecture of Shopify, Unicommerce, Shiprocket, and Meta CAPI
- [[07_Root_Cause_Analysis_RCA]] — 5-Whys and Ishikawa diagrams of expectation distortion
- [[08_Problem_Statement_&_Opportunity_Matrix]] — Core opportunity spaces for FDE intervention
- [[09_Metrics_Dictionary_&_Formulas]] — Formal definitions for Net ROAS, Contribution Margin, and Salvage Loss
- [[10_Transcript_Evidence_&_Quotes_Index]] — Chronological index of all 35+ transcript evidence quotes
- [[11_Assumptions_Debunked_&_Solution_Risks]] — Analysis of leadership assumptions and naive solution risks
- [[12_FDE_Data_Pipeline_&_Attribution_Stitching]] — Technical data pipeline, 4-tier waterfall, and API viability
- [[13_Solution_Architecture_&_Counter_Arguments]] — Four strategic pillars, counter-arguments, and trade-offs
