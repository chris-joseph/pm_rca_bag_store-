# 09. Metrics & Formulas Dictionary: Business & Product Telemetry

This master dictionary codifies every **business, financial, growth, and product metric** relevant to the Breltz Bags case study. Each metric is specified with its formal business definition, mathematical formula, concrete numerical calculation from Breltz Bags, transcript timestamp indicator (`[TS MM:SS]`), and strategic interpretation for the PM / FDE assignment.

---

## 📑 Master Telemetry Index

| # | Metric Name | Category | Transcript Status | Indicator / Timestamp | Primary Formula |
|---|---|---|---|---|---|
| 1 | **Gross / Topline Revenue** | Business / Financial | Verbatim | `[TS 00:47 - Aditya]` | $\sum (\text{Units Sold} \times \text{Selling Price})$ |
| 2 | **Contribution Margin (CM %)** | Business / Financial | Verbatim | `[TS 01:39 - Aditya]` | $\frac{\text{Net Revenue} - \text{Variable Costs}}{\text{Net Revenue}} \times 100$ |
| 3 | **Blended Return & RTO Rate** | Operations / Logistics | Verbatim | `[TS 02:07 - Aditya]` | $\frac{\text{Customer Returns} + \text{RTO Units}}{\text{Total Orders Dispatched}} \times 100$ |
| 4 | **Customer Return Rate (Post-Delivery)** | Operations / Product | Verbatim | `[TS 02:56 - Farhan]` | $\frac{\text{Delivered Units Returned}}{\text{Total Delivered Units}} \times 100$ |
| 5 | **COD RTO Rate** | Operations / Growth | Verbatim | `[TS 02:32 - Farhan]` | $\frac{\text{Undelivered COD Orders Returned}}{\text{Total COD Orders Dispatched}} \times 100$ |
| 6 | **COD Order Share %** | Growth / CX | Verbatim | `[TS 02:32 - Farhan]` | $\frac{\text{COD Orders}}{\text{Total Website Orders}} \times 100$ |
| 7 | **Reported ROAS** | Growth / Marketing | Verbatim | `[TS 04:11 - Sneha]` | $\frac{\text{Attributed Gross Purchase Value}}{\text{Ad Spend}}$ |
| 8 | **Net Realized ROAS (Effective ROAS)** | Financial / Growth | Analytical / Derived | `[NOT IN TRANSCRIPT: Derived Model]` | $\frac{\text{Retained Net Sales}}{\text{Ad Spend}}$ |
| 9 | **Reverse Pickup Cost per Unit** | Operations / Logistics | Verbatim | `[TS 07:27 - Farhan]` | Tariff per reverse pickup shipment |
| 10 | **Grade B Salvage Markdown Rate** | Operations / Inventory | Verbatim | `[TS 07:27 - Farhan]` | $\frac{\text{Units Degraded to Grade B/C}}{\text{Total Units Inspected}} \times 100$ |
| 11 | **Reverse Transit Lead Time** | Operations / Supply Chain | Verbatim | `[TS 07:27 - Farhan]` | Days from courier pickup to warehouse intake |
| 12 | **eCommerce Conversion Rate (CVR %)** | Product / Growth | Verbatim (Delta) | `[TS 12:11 - Aditya]` | $\frac{\text{Completed Orders}}{\text{Total Sessions}} \times 100$ |
| 13 | **Warehouse Grade A Salvageability Rate** | Operations / Product | Verbatim | `[TS 06:56 - Farhan]` | $\frac{\text{Unused Resellable Units}}{\text{Total Returned Units Inspected}} \times 100$ |
| 14 | **Omnichannel Revenue Share %** | Business Strategy | Verbatim | `[TS 01:19 - Aditya]` | $\frac{\text{Channel Gross Sales}}{\text{Total Gross Sales}} \times 100$ |
| 15 | **Attribution Tagging Coverage %** | Growth / Data Systems | Verbatim | `[TS 08:48 - Sneha]` | $\frac{\text{Orders with Valid UTM}}{\text{Total Shopify Orders}} \times 100$ |
| 16 | **Post-Purchase Survey Completion Rate** | CX / Attribution | Verbatim | `[TS 15:01 - Sneha]` | $\frac{\text{Surveys Completed}}{\text{Total Order Confirmations}} \times 100$ |

---

## 🧮 Detailed Metric Specifications

### 1. Gross / Topline Revenue
- **Indicator**: `[TS 00:47 - Aditya Menon]`
- **Definition**: The total aggregate transactional value of products sold across all omnichannel distribution channels before deducting discounts, customer returns, logistics chargebacks, or operational taxes.
- **Mathematical Formula**:
  $$\text{Gross Revenue} = \sum_{i=1}^{n} (\text{Units Sold}_i \times \text{Selling Price}_i)$$
- **Breltz Worked Example**:
  $$\text{FY2023-24 Topline Revenue} = ₹38,00,00,000 \quad (₹38\text{ Crore})$$
  Growing at **+40% YoY** `[TS 01:39 - Aditya]`, implying previous financial year revenue of:
  $$₹38\text{ Cr} \div 1.40 \approx ₹27.14\text{ Cr} \quad [\text{NOT IN TRANSCRIPT: Derived baseline calculation}]$$
- **Strategic Significance**: Confirms strong brand demand and customer willingness to purchase, proving that top-of-funnel customer acquisition is working while bottom-of-funnel realization is failing.

---

### 2. Contribution Margin (CM %)
- **Indicator**: `[TS 01:39 - Aditya Menon]`, `[TS 15:19 - Aditya Menon]`
- **Definition**: The percentage of net sales revenue remaining after paying all direct variable costs associated with manufacturing, shipping, marketing, return logistics, and payment processing. This margin covers fixed corporate overhead and generates enterprise net profit.
- **Mathematical Formula**:
  $$\text{Contribution Margin \%} = \frac{\text{Net Revenue} - \text{Total Variable Costs}}{\text{Net Revenue}} \times 100$$
  $$\text{Variable Costs} = \text{COGS} + \text{Forward Freight} + \text{Reverse Courier} + \text{QC/Repackaging} + \text{Salvage Markdown} + \text{Ad Spend}$$
- **Breltz Worked Example**:
  - **Historical Performance (2 Years Ago)**: $\text{CM} \approx 22\%$
  - **Current Reality**: $\text{CM} \approx 9\%$ `[TS 01:39]`
  - **Margin Collapse / Delta**:
    $$\Delta \text{CM} = 9\% - 22\% = -13\% \quad (-1,300\text{ basis points})$$
  - On ₹38 Cr revenue, this 1,300 bps drop represents an annual loss of:
    $$₹38\text{ Cr} \times 13\% = ₹4.94\text{ Crore in lost profit contribution!}$$
  - **Target OKR**: $\text{CM} \ge 18\%$ within two quarters `[TS 15:19]`.

---

### 3. Blended Return & RTO Rate
- **Indicator**: `[TS 02:07 - Aditya Menon]`, `[TS 02:15 - Farhan Qureshi]`
- **Definition**: The overall proportion of dispatched e-commerce orders that fail to result in retained sales and return to the warehouse, combining both customer-initiated post-delivery returns and undelivered courier Return to Origin (RTO) parcels.
- **Mathematical Formula**:
  $$\text{Blended Return Rate \%} = \frac{\text{Delivered Returns} + \text{RTO Parcels}}{\text{Total Orders Dispatched}} \times 100$$
- **Breltz Worked Example**:
  $$\text{Dashboard Number} \approx 30\% \quad [TS\ 02:07]$$
  On approximately ₹38 Cr in sales, a 30% blended return rate means **~₹11.4 Crore worth of gross merchandise** is shipped out and subsequently hauled back to Farhan's warehouse every year.

---

### 4. Customer-Initiated Return Rate (Post-Delivery)
- **Indicator**: `[TS 02:32 - Farhan Qureshi]`, `[TS 02:56 - Farhan Qureshi]`
- **Definition**: The percentage of successfully delivered orders that customers intentionally initiate a return for within the return window. This represents the most financially damaging leakage because the merchant incurs forward delivery shipping, reverse courier pickup, inspection labor, and product repackaging.
- **Mathematical Formula**:
  $$\text{Customer Return Rate \%} = \frac{\text{Units Returned by Customers Post-Delivery}}{\text{Total Units Delivered Successfully}} \times 100$$
- **Breltz Channel Benchmark Breakdown**:
  - **Website (D2C)**: **21% – 22%** `[TS 02:56]`
  - **Myntra**: **31%** (Worst performing channel) `[TS 02:56]`
  - **Amazon**: **13% – 14%** (Benchmark channel) `[TS 02:56]`
  - **Executive Target**: Reduce website customer returns to **< 12%** `[TS 15:19 - Aditya]`.

---

### 5. Cash on Delivery (COD) Return to Origin (RTO) Rate
- **Indicator**: `[TS 02:32 - Farhan Qureshi]`
- **Definition**: The failure rate of COD shipments where the parcel is dispatched but cannot be delivered because the recipient refuses the package at the doorstep, cancels on delivery, or is unreachable by the 3PL courier.
- **Mathematical Formula**:
  $$\text{COD RTO Rate \%} = \frac{\text{Undelivered COD Parcels Returned}}{\text{Total Dispatched COD Orders}} \times 100$$
- **Breltz Worked Example**:
  $$\text{COD RTO Rate} = 17\% - 18\% \quad [TS\ 02:32]$$
  Since COD represents 35% of website orders, the net contribution of COD RTO to total website orders is:
  $$\text{Net Web RTO Impact} = 35\% \times 17.5\% \approx 6.1\% \text{ of all website dispatches}$$

---

### 6. Cash on Delivery (COD) Order Share
- **Indicator**: `[TS 02:32 - Farhan Qureshi]`
- **Definition**: The proportion of website transactions where the buyer elects to pay cash upon physical delivery rather than paying upfront via digital prepaid methods (UPI, credit/debit card, net banking).
- **Mathematical Formula**:
  $$\text{COD Share \%} = \frac{\text{Total COD Orders}}{\text{Total Website Orders Placed}} \times 100$$
- **Breltz Value**: **35% of website orders** `[TS 02:32]`. 65% are prepaid.

---

### 7. Reported Return on Ad Spend (Reported ROAS)
- **Indicator**: `[TS 04:11 - Sneha Kulkarni]`, `[TS 04:34 - Sneha Kulkarni]`
- **Definition**: The gross advertising efficiency metric reported by Meta Ads Manager or Google Ads dashboard, calculated by dividing the pixel-attributed purchase value by the ad spend incurred. It is calculated on a 7-day click, 1-day view attribution window on the day of order placement, with zero post-purchase return deduction.
- **Mathematical Formula**:
  $$\text{Reported ROAS} = \frac{\text{Pixel-Attributed Gross Purchase Value}}{\text{Advertising Spend}}$$
- **Breltz Operating Thresholds**:
  - **Scaling Rule**: Scale campaign if Reported ROAS $> 3.0\text{x}$ `[TS 04:11]`
  - **Kill Rule**: Pause/kill campaign if Reported ROAS $< 1.8\text{x}$ for 1 week `[TS 04:11]`
  - **Company Target**: Blended target $\approx 3.0\text{x}$ `[TS 04:11]`
  - **Commuter 28L Hero Ads (Riya UGC)**: Reporting **4.5x – 5.0x ROAS** `[TS 04:11]`!

---

### 8. Net Realized ROAS (Effective ROAS)
- **Indicator**: `[NOT IN TRANSCRIPT: Derived Analytical Metric for Hawky FDE Diagnosis]`
- **Definition**: The true post-return advertising efficiency metric, calculated by dividing the net retained sales revenue (after subtracting customer returns and RTOs) by the ad spend.
- **Mathematical Formula**:
  $$\text{Net Realized ROAS} = \frac{\text{Gross Attributed GMV} - (\text{Customer Returns} + \text{RTO GMV})}{\text{Advertising Spend}}$$
- **Breltz Simulation (Commuter 28L UGC Ad Set)**:
  - Spend = ₹1,00,000
  - Reported Gross Revenue = ₹5,00,000 (5.0x Reported ROAS)
  - Gross Returns & RTO ($\approx 32\%$ on web) = ₹1,60,000
  - Retained Revenue = ₹3,40,000
  - **Net Realized ROAS**:
    $$\text{Net ROAS} = \frac{₹3,40,000}{₹1,00,000} = \mathbf{3.40x}$$
  - When reverse shipping (64 returns @ ₹160 = ₹10,240) and packaging/salvage losses are deducted, the net cash return matches the collapsed 9% contribution margin.

---

### 9. Reverse Pickup Cost per Unit
- **Indicator**: `[TS 07:27 - Farhan Qureshi]`
- **Definition**: The direct tariff billed by third-party logistics couriers (Shiprocket / Delhivery / Bluedart) to execute a doorstep reverse pickup from the customer's residence and transport the return back to Farhan's Bengaluru warehouse.
- **Mathematical Formula**: Direct tariff per shipment:
  $$\text{Reverse Freight} = ₹140 \text{ to } ₹180 \text{ per package (varying by destination pincode)}$$
- **Strategic Significance**: Represents a 100% deadweight cash outflow on every customer return, regardless of whether the bag is pristine or damaged.

---

### 10. Grade B / Salvage Markdown Rate
- **Indicator**: `[TS 07:27 - Farhan Qureshi]`
- **Definition**: The proportion of returned units that fail to qualify for restock as brand-new inventory (Grade A) due to transit scuffs, damaged packaging, or customer handling, forcing Breltz to liquidate them in a secondary "seconds sale" at a heavy markdown.
- **Mathematical Formula**:
  $$\text{Salvage Markdown Rate \%} = \frac{\text{Returned Units Classified as Grade B/C}}{\text{Total Returned Units Inspected}} \times 100$$
- **Breltz Value**:
  - **Rate**: **12% of returned units** `[TS 07:27]`
  - **Liquidation Markdown**: **40% discount off retail price** `[TS 07:27]`
- **Worked Loss Example**: On a bag retailing for ₹2,500 `[NOT IN TRANSCRIPT: Assumed AOV]`, a 40% discount represents a direct gross margin loss of ₹1,000 per Grade B unit.

---

### 11. Reverse Transit Lead Time (Inventory Lock-up Days)
- **Indicator**: `[TS 07:27 - Farhan Qureshi]`
- **Definition**: The average number of days elapsed between a customer handing over a returned parcel to the reverse courier and the physical intake and QC scan at the central warehouse. During this window, inventory is completely frozen and cannot be allocated to new orders.
- **Mathematical Value**: **8 to 10 days** `[TS 07:27]`.
- **Concrete Impact**: During peak scaling, **300 units of the hero Commuter 28L were locked in reverse transit**, causing stockouts on the website and turning away high-intent, full-price buyers `[TS 07:27]`.

---

### 12. eCommerce Conversion Rate Lift (CVR Lift)
- **Indicator**: `[TS 12:05 - Aditya Menon]`, `[TS 12:11 - Aditya Menon]`
- **Definition**: The relative percentage increase in the proportion of website sessions that convert into paid orders following a promotional or policy modification.
- **Mathematical Formula**:
  $$\text{Relative CVR Lift \%} = \frac{\text{New CVR} - \text{Baseline CVR}}{\text{Baseline CVR}} \times 100$$
- **Breltz Value**:
  $$\text{CVR Lift Post-Free Returns (Diwali)} = \mathbf{+18\%} \quad [TS\ 12:11]$$
- **Unintended Consequence**: Because the policy was unconditional and frictionless, this 18% top-of-funnel conversion increase triggered the high-return "bracketing" crisis `[TS 11:50 - Pooja]`.

---

### 13. Warehouse Grade A Salvageability Rate
- **Indicator**: `[TS 06:56 - Farhan Qureshi]`
- **Definition**: The proportion of returned units that pass warehouse quality control in flawless, pristine condition—with tags intact, zippers working, and zero material blemishes—allowing them to be returned to active inventory without physical repair.
- **Mathematical Formula**:
  $$\text{Grade A \%} = \frac{\text{Returned Units Graded A}}{\text{Total Returned Units Inspected}} \times 100$$
- **Breltz Value**: **75% to 80% of Commuter returns** `[TS 06:56]`.
- **Diagnostic Deduction**: Overwhelmingly disproves the initial hypothesis of manufacturing or vendor defects.

---

### 14. Omnichannel Revenue Share %
- **Indicator**: `[TS 01:19 - Aditya Menon]`
- **Definition**: The relative contribution of each distribution channel to total gross revenue.
- **Mathematical Formula**:
  $$\text{Channel Share \%} = \frac{\text{Channel Gross Sales}}{\text{Total Annual Gross Sales (₹38 Cr)}} \times 100$$
- **Breltz Channel Split**:
  $$\text{Website (D2C)}: 55\% \quad (₹20.90\text{ Cr}) \quad [\text{NOT IN TRANSCRIPT: Derived}]$$
  $$\text{Amazon}: 25\% \quad (₹9.50\text{ Cr}) \quad [\text{NOT IN TRANSCRIPT: Derived}]$$
  $$\text{Myntra}: 12\% \quad (₹4.56\text{ Cr}) \quad [\text{NOT IN TRANSCRIPT: Derived}]$$
  $$\text{Corporate Gifting \& Pop-ups}: 8\% \quad (₹3.04\text{ Cr}) \quad [\text{NOT IN TRANSCRIPT: Derived}]$$

---

### 15. Attribution Tagging Coverage %
- **Indicator**: `[TS 08:48 - Sneha Kulkarni]`
- **Definition**: The proportion of Shopify customer orders that carry valid, deterministically identifiable UTM tracking parameters connecting the order to an acquisition campaign.
- **Mathematical Formula**:
  $$\text{Attribution Coverage \%} = \frac{\text{Shopify Orders with Valid UTM Parameters}}{\text{Total Shopify Orders Placed}} \times 100$$
- **Breltz Value**: **Only ~40% of orders** `[TS 08:48]`. The remaining 60% arrive as untagged direct, organic, or cross-device traffic, blinding leadership to campaign performance.

---

### 16. Post-Purchase Survey Completion Rate
- **Indicator**: `[TS 15:01 - Sneha Kulkarni]`
- **Definition**: The proportion of checkout customers who complete the optional post-purchase "How did you hear about us?" survey widget.
- **Mathematical Formula**:
  $$\text{Survey Completion Rate \%} = \frac{\text{Surveys Completed}}{\text{Total Order Confirmations Rendered}} \times 100$$
- **Breltz Value**: **~60% of customers** `[TS 15:01]`. However, options conflate channels (e.g. "Instagram" vs "Influencer" overlap), limiting diagnostic precision `[TS 15:08 - Meera]`.

---

### 17. Custom Audience Match Rate %
- **Indicator**: `[NOT IN TRANSCRIPT: Technical Telemetry for Hawky FDE Pipeline]`
- **Definition**: The proportion of customer records (SHA-256 hashed emails and phone numbers) in a Custom Audience container that Meta successfully matches to active Facebook and Instagram user profiles.
- **Mathematical Formula**:
  $$\text{Match Rate \%} = \frac{\text{Matched Meta User Profiles in Container}}{\text{Total Hashed Customer Records Ingested}} \times 100$$
- **Industry Benchmark**: Typically **50% – 70%** for e-commerce PII.
- **Strategic Utility for Breltz**: Measures the coverage efficiency of the **Audience Suppression List** (container ID) used to prevent serial bracket shoppers and chronic COD returners from being served ads `[TS 11:50]`. For full architecture, see [[11_Assumptions_Debunked_&_Solution_Risks]].

---
**Related Links**:
- [[00_Index_MOC]]
- [[01_Company_&_Business_Overview]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[04_Channel_&_SKU_Analysis]]
- [[06_Systems_&_Data_Silos]]
- [[07_Root_Cause_Analysis_RCA]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
- [[11_Assumptions_Debunked_&_Solution_Risks]]
