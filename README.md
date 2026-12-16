# MapleCore | Procurement Spend & Supplier Optimization

**End-to-end procurement analytics and supplier decision support**

[Explore the live interactive dashboard](https://maplecore-procurement.vercel.app) · [Reproduction guide](documentation/REPRODUCE.md) · [Validation results](documentation/validation.json)

`MySQL` · `Python` · `Pandas` · `Power BI` · `DAX` · `JavaScript` · `Vercel`

## Project overview

MapleCore Manufacturing Ltd. is a fictional manufacturing company used to explore a real business problem: how can procurement managers understand purchasing value, evaluate suppliers beyond cost, and identify areas for commercial and operational improvement?

This portfolio project combines transaction-level analysis, multi-criteria supplier scoring and interactive reporting to support procurement decisions. The original BI solution was built in Power BI, with a separate browser-based recreation hosted on Vercel for accessible portfolio viewing. AI-assisted development supported implementation and packaging.

| Purchase orders | Original PO value | Negotiated PO value | Negotiated savings | Savings rate |
| ---: | ---: | ---: | ---: | ---: |
| 777 | $49.30M | $45.37M | $3.93M | 7.97% |

*These are purchase-order values and negotiated price reductions, not verified expenditure or realized savings.*

## Business questions

- How is procurement value distributed across suppliers, categories and time?
- Which suppliers combine competitive savings with delivery, quality and compliance performance?
- How do supplier rankings change when management priorities change?
- Which categories warrant further commercial review, and which transactions explain the findings?

## Dashboard

### Procurement Overview

![Procurement Overview](screenshots/1.Overview.jpeg)

The Office Supplies filter shows 174 orders, $10.85M in original PO value and a 7.78% savings rate. The charts compare order status, monthly values and suppliers.

### Supplier Performance

![Supplier Performance](screenshots/2.%20Supplier%20Performance.jpeg)

The Business Weighted scenario ranks suppliers using the full dataset. Alpha Inc’s profile appears alongside the ranking, with filtered operational metrics below.

### Savings & Opportunities

![Savings & Opportunities](screenshots/3.%20Savings%20%26%20Opportunities.jpeg)

The 7.97% company benchmark provides context for category savings gaps. The scatter plot compares original PO value with savings rate.

### Supplier Deep Dive

![Supplier Deep Dive](screenshots/4.%20Supplier%20Deep%20Dive.jpeg)

Beta Supplies’ financial and operational indicators appear above monthly trends in PO value, negotiated savings, savings rate and delivery time.

### Supplier Deep Dive — Quality and category comparison

![Supplier Deep Dive — Quality and category comparison](screenshots/3.5.%20Savings%20%26%20Opportunities.jpeg)

The lower section shows defect and compliance trends, Beta Supplies’ historical assessment, category comparisons and the start of its purchase order history.

### Purchase Order Explorer

![Purchase Order Explorer](screenshots/5.%20Purchase%20Order%20Explorer.jpeg)

The unfiltered explorer shows all 777 purchase orders, summary metrics, transaction filters and individual order records.

## Analytical workflow

1. **Python:** inspected 777 unique orders, evaluated missingness, corrected one invalid delivery date, calculated PO values and negotiated savings, and preserved unknown quality records.
2. **MySQL:** used staging and typed tables, reconciled financial totals, analyzed monthly and category trends, evaluated supplier concentration, and calculated operational KPIs.
3. **Python supplier assessment:** normalized four KPIs onto a relative 0–100 scale, weighted them according to four management scenarios, tested rank sensitivity and produced supplier profiles.
4. **Power BI:** implemented the semantic model, DAX measures, interactive visuals and drill-through reporting.
5. **Web companion:** reproduced the analytical experience using client-side JavaScript with a reproducible build and automated checks; deployed to Vercel.

## Key findings and recommended actions

| Finding | Management implication |
| --- | --- |
| Alpha Inc ranks first across all four scenarios, with the lowest recorded defect rate (2.25%). | Consider preferred-supplier status and review delivery speed. |
| Beta Supplies has the highest savings rate (8.28%) but a 9.35% defect rate and 75.64% compliance. It moves from fourth to second under cost-focused weights. | Use selectively for cost-sensitive, lower-risk purchases while addressing operational weaknesses. |
| Delta Logistics has a 14.43% recorded defect rate and 60.82% compliance, the weakest observed results. | Prioritize supplier review and corrective action before considering alternative sourcing. |
| Raw Materials has the largest negative category savings gap (−0.25 percentage points). Office Supplies accounts for $10.85M in PO value and has a −0.19 pp gap. | Investigate commercial terms and purchasing mix rather than assuming additional savings are guaranteed. |

## Supplier scoring methodology

The assessment uses the four rounded historical supplier KPIs: savings and compliance (higher is better), lead time and defect rate (lower is better). Min–max normalization converts each measure into a relative score out of 100. Composite scores use the following weights.

| Scenario | Savings | Delivery | Quality | Compliance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Equal weight | 25% | 25% | 25% | 25% |
| Business weighted | 25% | 15% | 35% | 25% |
| Cost focused | 50% | 20% | 15% | 15% |
| Operations focused | 15% | 20% | 40% | 25% |

Historical scores remain fixed under transaction filters; switching the scoring scenario changes the selected historical ranking. Normalized scores are relative to five suppliers, not absolute performance grades.

## Repository structure

```text
data/            Source and validated analytical CSVs
python/          Portable notebook and scoring reproduction
sql/             Read-only analytical queries and original working script
powerbi/         Editable PBIP, PBIR and TMDL report/model definitions
web/             Public companion source, build script and tests
documentation/   Reproduction guide, validation and data provenance
screenshots/     Web dashboard previews
```

See [reproduction instructions](documentation/REPRODUCE.md) for opening Power BI, running Python and SQL, or building the website locally. The original Power BI project requires setting its `DataFolder` parameter before refresh.

## Data source and limitations

Data: Shahriar Kabir, [Procurement KPI Analysis Dataset](https://www.kaggle.com/datasets/shahriarkabir/procurement-kpi-analysis-dataset), Kaggle. Kaggle lists the dataset under CC0, which permits public redistribution. See [data provenance](documentation/DATA-LICENSE.md). The dataset licence does not automatically license this project's code.

- Coverage: January 2022 to January 1, 2024; January 2024 is a partial month.
- 88 delivery dates and 136 defect records are missing; unknowns are excluded from relevant denominators rather than replaced with zero.
- Delivery lead time is not on-time performance; no promised delivery date is available. Defect rates use ordered quantities with known defect counts, not verified received quantities.
- The savings rate uses aggregate negotiated savings divided by aggregate original PO value. A category's savings gap is a comparison with the company benchmark, not evidence of overpayment.
- The fictional case and limited supplier population support exploratory recommendations, not causal claims or confirmed savings forecasts.

## Validation

Financial amounts reconcile to cents: $49,304,822.86 original PO value, $45,373,696.39 negotiated value and $3,931,126.47 negotiated savings. The web tests check these totals, missingness, category metrics, supplier KPIs, scenario rankings and filter behavior.

**Live dashboard:** https://maplecore-procurement.vercel.app

The portable Python notebook and scoring reproduction were rerun against the validated inputs; the rebuilt web analytical tests passed. Screenshots were captured from the rebuilt web application. See the [reproduction guide](documentation/REPRODUCE.md) for verification scope.
