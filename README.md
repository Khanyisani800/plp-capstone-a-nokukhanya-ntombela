# Track A Data Analytics Capstone

## 1. Project Brief (Phase 1: Ask)

### Primary Stakeholder
* **Role & Team:** Head of Retail & E-Commerce Operations
* **Context:** Retail leadership needs a clear view of sales trends, product mix, and customer value before planning upcoming promotional campaigns and inventory allocation.

### Business Problem & Decision
* **Business Problem:** Sales, product, and customer records have not been analysed together systematically, making it unclear which products and regions drive sustainable growth or which customer segments are high-value versus at risk of churning.
* **Decision to Be Made:** Decide where to target the next promotional campaign, which product categories and regions to prioritise for stock and growth focus, and how to re-engage at-risk customers without blanket discounting.

### Analytical Questions
1. **Revenue & Growth Trend:** How have monthly revenue, order volume, and average order value trended over time, and where are the strongest growth or seasonal peaks?
2. **Product Mix & Regional Drivers:** Which product categories and regions contribute the highest share of revenue and orders, and which show high volume but weak order values or higher return/cancellation rates?
3. **Customer Value & Risk (RFM):** How do customers segment across Recency, Frequency, and Monetary (RFM) value, and which segments represent top loyalists versus high-risk churn candidates?
4. **Segment Differences (Statistical Test):** Is there a statistically significant difference in order value or spend across customer segments or regions?
5. **Promotion & Retention Targeting:** Which specific customer segments and product/region combinations offer the highest return for targeted promotions or retention outreach?

### Success Criteria
* **Analytical Completeness:** All five analytical questions are answered with reproducible SQL and Python workflows, a six-dimension data-quality audit, a cleaning log, RFM segmentation, time-series analysis, and at least one interpreted statistical test.
* **Decision Readiness:** Delivers specific, quantified recommendations with honest data limitations so leadership can act on campaign and inventory choices.
* **Measurable Target:** Identify the top-performing and at-risk customer/product segments driving the majority of revenue or churn risk, and set baseline KPIs to monitor after rollout.
---

## 2. Key Findings
* **Finding 1 (Revenue & Category Drivers):** Across 6,174 cleaned order rows (from 6,245 raw rows across 1,200 cleaned customers), **Electronics** leads gross revenue at 5,641,989.69 (1,250 line items; 3,763 units; average unit price 1,499.76), while **Beauty & Personal Care** (3,835 units; avg unit price 322.52) and **Groceries & Pantry** (3,632 units; avg unit price 196.30) move high unit volumes at lower average prices and show 194 and 176 cancelled/returned items respectively.
* **Finding 2 (RFM Customer Value & Churn Risk):** **Champions / Loyal** (491 of 1,200 customers) drive 6,660,096.99 in monetary value (averaging 6.68 orders, 13,564.35 spend, and 68.73 days recency), while **At-Risk High Value** (99 customers; 766,221.75 total monetary value; 5.10 average orders) have gone an average of 224.58 days without ordering and **Standard / Occasional** (557 customers; 2,536,973.13 total) average 216.17 days recency.
* **Finding 3 (Statistical Segment / Regional Comparison):** Tested customer total spend across regions using a Kruskal-Wallis test in `notebooks/02_eda_analysis.ipynb` (`H = [insert H]`, `p = [insert p]`), pairing regional revenue/order patterns from `sql/queries.sql` with RFM segment tiers to separate high-value repeat buyers from dormant accounts.
* **Key Recommendations:** Launch a targeted win-back offer for the 99 **At-Risk High Value** customers (766,221.75 combined spend; ~225 days inactive) rather than broad discounting, bundle or cross-sell higher-margin add-ons with high-volume **Beauty & Personal Care** and **Groceries & Pantry** orders, and protect stock availability on **Electronics**.
* **Limitations:** Analysis uses synthetic retail data (1,215 raw customers and 6,245 raw orders) with imputed missing prices/regions, capped 99th-percentile unit prices, a late-2026 reference cutoff (`2026-12-08`) with sparse December 2026 orders, and 1 residual duplicate order row flagged in the post-cleaning uniqueness check.

---

## 3. Tools & Stack
* **Python:** `pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `seaborn`, `openpyxl` (see `requirements.txt`)
* **SQL & Database:** SQLite (`pd.read_sql`, `sql/queries.sql`)
* **BI Dashboard & Spreadsheet:** Looker Studio / Power BI / Tableau, Microsoft Excel (`reports/stakeholder_summary.xlsx`)
* **Version Control & Notebooks:** Git, GitHub, Google Colab / Jupyter Notebook / VS Code

---

## 4. Repository Structure

```text
plp-capstone-a-nokukhanya-ntombela/
├── README.md
├── requirements.txt
├── data/
│   └── README.md
├── src/
│   └── cleaning.py
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── sql/
│   └── queries.sql
└── reports/
    ├── executive_summary.md
    ├── visual_report.pdf
    ├── slides.pdf
    └── stakeholder_summary.xlsx
