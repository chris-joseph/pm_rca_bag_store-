---
custom-width: 100
---
# 02. Stakeholder Roles, Perspectives & Conflict Analysis

During the discovery call between Breltz Bags and Hawky.ai `[TS 00:00 - 17:21]`, four key Breltz leaders participated alongside Hawky's solutions and engineering team. Each stakeholder operates with distinct domain responsibilities, operational KPIs, and entrenched mental models regarding why returns have escalated to ~30% `[TS 02:07]`.

---

## 👥 Stakeholder Roster & Domain Ownership

```mermaid
graph TD
    subgraph Breltz Bags Leadership
        AM["Aditya Menon<br/><b>Co-founder & CEO</b><br/>P&L, Topline & Margin"]
        SK["Sneha Kulkarni<br/><b>Head of Growth</b><br/>Performance Ads, ROAS, CAC"]
        FQ["Farhan Qureshi<br/><b>Head of Operations</b><br/>Warehouse, Fulfillment, Logistics"]
        PI["Pooja Iyer<br/><b>CX Lead</b><br/>Support, Tickets, CSAT"]
    end
    subgraph Hawky.ai Engagement Team
        KB["Karan Bhatia<br/><b>Solutions Lead</b><br/>Diagnosis & Architecture"]
        MN["Meera Nair<br/><b>Forward Deployed Engineer</b><br/>Data Pipelines & Proof-of-Concept"]
    end

    AM <--> SK
    AM <--> FQ
    AM <--> PI
    SK <--> FQ
    PI <--> FQ
    KB <--> AM
    MN <--> SK
    MN <--> FQ
    MN <--> PI
```

---

## 🧩 Comprehensive Stakeholder Alignment & Conflict Matrix

| Stakeholder | Official Role | Primary Incentives & KPIs | Stated Return Hypothesis | Ground Truth / Data Validation | Key Verbatim Call Quote | Timestamp Indicator |
|---|---|---|---|---|---|---|
| **Aditya Menon** | Co-founder & CEO | Contribution Margin (Target: ≥18%), Topline (₹38 Cr), Enterprise P&L | "Returns are eating our margins alive. We pay twice. Nobody has data; everyone has a feeling." | **Partially Self-Inflicted Policy**: Aditya championed unconditional Free Returns at Diwali to lift conversion (+18%), without tracking cohort returns or net ROAS. | *"Everyone has a feeling. Farhan thinks it's quality, Pooja thinks it's sizing, Sneha thinks it's COD customers who are not serious. Nobody has a number... We're flying blind."* | `[TS 01:39, 06:17, 09:43, 12:05]` |
| **Sneha Kulkarni** | Head of Growth & Marketing | Gross ROAS (Target: ≥3.0x), Purchase Volume, Blended CAC | "COD customers aren't serious. Meta ads are massive winners (Commuter 28L doing 4.5-5.0x ROAS)." | **Systemic Attribution Blindspot**: Meta reports gross ROAS on day-of-purchase. Return data is never passed back to Meta CAPI. Her best-performing ads drive the highest returns. | *"The dashboard is correct for what it measures. It's just that we can't see returns by campaign. If I could, I would cut the bad ones."* | `[TS 04:11, 06:27, 09:12, 09:35]` |
| **Farhan Qureshi** | Head of Operations & Supply Chain | Logistics Cost (₹140-180/return), Warehouse Throughput, Stockout Prevention | "Suspected poor quality and defective stitching from our new Ludhiana vendor." | **Empirically Disproven by QC**: Farhan's own warehouse QC data reveals **75% - 80% of Commuter returns are Grade A** (completely unused, tags intact). Defect rate is only 4-5%. | *"When the returns come back to the warehouse, our QC team grades them... Around 75-80 percent of the Commuter returns are grade A. Like, they didn't even use it... So it's not like they're breaking."* | `[TS 02:32, 06:37, 06:56, 07:27]` |
| **Pooja Iyer** | Customer Experience Lead | Freshdesk Ticket Resolution, CSAT, Return Processing | "Size/laptop fit and color mismatches (Sage looks grey, Rose looks brown) are driving returns." | **Highly Accurate**: Customer voice reflects exact discrepancies created by marketing (16" claim vs. 15.6" spec, filtered sunset influencer reels). However, support tickets are unlinked to orders. | *"I've had at least a few tickets that literally say 'I saw the girl put her laptop and lunch box and everything, mine doesn't fit like that'... More than half pick 'Didn't like the product' on the dropdown, which tells us nothing."* | `[TS 05:02, 05:14, 06:04, 10:50, 11:06]` |
| **Karan Bhatia** | Hawky Solutions Lead | Diagnostic Scoping, Client Alignment | Dissect operational disconnects and guide Breltz toward a unified diagnostic framework. | Identified that Amazon's 13-14% return rate provides a real-world benchmark proving product viability. | *"So most people are sending back a perfectly fine product... Interesting that Amazon is so much lower. We'll come back to that."* | `[TS 00:24, 03:05, 07:22]` |
| **Meera Nair** | Hawky Forward Deployed Engineer (FDE) | Data Modeling, Pipeline Architecture, Prototype Engineering | Identify data schemas, join keys, and automated feedback loops. | Discovered that Shopify Order IDs exist in the weekly warehouse returns sheet, providing the missing link to ad attribution. | *"So the return request and the conversation are two different systems... So Meta thinks every one of those purchases was a success."* | `[TS 05:48, 09:22, 14:32, 16:35]` |

---

## ⚔️ The Monday Meeting Dilemma: Hypotheses vs. Realities

The leadership team suffers from siloed operational metrics, leading to finger-pointing rather than systemic problem solving:

```mermaid
graph TD
    subgraph "Siloed Mental Models"
        H1["Sneha: 'It's irresponsible COD customers' [TS 06:27]"]
        H2["Farhan: 'It's the new Ludhiana vendor's QC' [TS 06:37]"]
        H3["Pooja: 'It's misleading photos & sizes' [TS 06:04]"]
        H4["Aditya: 'We need growth, so returns must be free' [TS 12:05]"]
    end

    subgraph "Hard Data Reality"
        R1["COD RTO is 17-18%, but Prepaid Customer Returns are 21-22% [TS 02:32, 02:56]"]
        R2["75-80% of returns are Grade A (flawless, unused) [TS 06:56]"]
        R3["Ad copy claims 16-inch; spec is 15.6-inch; reels use Goa sunset filters [TS 10:22, 11:20]"]
        R4["Free returns enabled risk-free multi-item bracketing [TS 11:50]"]
    end

    H1 -.->|Contradicted by| R1
    H2 -.->|Disproven by| R2
    H3 ===>|Confirmed by| R3
    H4 -.->|Backfired via| R4
```

### Diagnostic Takeaways for Solution Design
1. **Pooja is closest to the truth** `[TS 06:04, 10:50]`, but her qualitative insights are trapped in free-text Freshdesk tickets and disconnected Google Sheets `[TS 05:14, 05:51]`.
2. **Sneha's incentives are perverse**: By optimizing for Meta-reported ROAS `[TS 04:11]`, she is rewarded for scaling ads that generate maximum customer returns `[TS 09:12]`.
3. **Farhan is bearing the operational brunt**: His warehouse team spends 50% of their weekly bandwidth repacking pristine bags that should never have been mis-sold `[TS 07:27, 15:51]`.
4. **Aditya needs a single source of truth**: Replacing "feelings" with an automated, closed-loop attribution engine connecting Marketing Spend → Order ID → Return Reason → QC Grade `[TS 06:17, 15:19]`.

---
**Related Links**:
- [[00_Index_MOC]]
- [[01_Company_&_Business_Overview]]
- [[03_Financial_&_Unit_Economics_Breakdown]]
- [[06_Systems_&_Data_Silos]]
- [[07_Root_Cause_Analysis_RCA]]
- [[09_Metrics_Dictionary_&_Formulas]]
- [[10_Transcript_Evidence_&_Quotes_Index]]
