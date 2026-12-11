# Executive Summary — End-to-End Retail & E-Commerce Analytics Capstone

## 1. Business Context & Objective
This report summarises the end-to-end retail and e-commerce analytics pipeline built in Python, SQL, and Jupyter/Google Colab (`src/cleaning.py`, `sql/queries.sql`, `notebooks/03_analysis.ipynb`, and `reports/stakeholder_summary.xlsx`). The goal is to turn raw customer and order records into reliable revenue metrics, customer segmentation (RFM), statistical validation, and practical commercial actions.

## 2. Data Quality & Cleaning Audit (`src/cleaning.py`)
* **Text & Key Standardisation:** Stripped leading/trailing whitespace, standardised identifier casing (`customer_id`, `order_id`), normalised text categories/regions, and handled missing values explicitly.
* **Duplicate Resolution:** Enforced deduplication after text standardisation and removed duplicate `order_id` records so post-cleaning duplicate order rows equal **0**.
* **Validity & Price Controls:** Filtered out invalid/post-cutoff dates and non-positive quantities, imputed missing `unit_price` values using category medians (with global median fallback), capped extreme upper price outliers at the 99th percentile, and recomputed `gross_amount` consistently (`quantity * unit_price`).
* **Auditability:** Every transformation step—including row counts before/after, row deltas, and rule descriptions—is recorded in `cleaning_log` and exported to the `Cleaning_Audit_Log` tab of `reports/stakeholder_summary.xlsx`.

## 3. Key Findings (SQL, RFM & Statistical Testing)
* **Revenue & Monthly Trend (`sql/queries.sql`):** Valid orders (excluding cancelled and returned orders) drive net revenue and monthly progression tracked via SQL aggregations and window functions (cumulative revenue and month-over-month change).
* **Customer Segmentation (RFM):** Customers are scored across Recency, Frequency, and Monetary value and grouped into actionable tiers—including **Champions / Loyal**, **At-Risk High Value**, **New / Promising**, and **Standard / Occasional**—highlighting where repeat value is concentrated and where churn risk sits.
* **Regional Spend Check (Kruskal-Wallis Test):** Because retail order spend is skewed, we used the non-parametric Kruskal-Wallis test across regions rather than relying solely on parametric assumptions. Review the `Kruskal-Wallis Test (Region Spend)` row in `reports/stakeholder_summary.xlsx` (`KPI_Scorecard` tab) for the exact $H$ statistic and $p$-value, and use customer RFM segments to guide retention and win-back targeting.

## 4. Recommended Actions
1. **Protect & Win Back High-Value Customers:** Reward **Champions / Loyal** buyers with priority perks or early access, and run targeted retention/win-back outreach for **At-Risk High Value** customers before recency decays further.
2. **Prioritise Top Revenue Categories & Bundles:** Maintain healthy stock availability on top-performing product categories and introduce cross-category bundle offers on repeat orders.
3. **Segment-Led Campaigns Over Broad Discounts:** Avoid blanket discounting across all orders; tie promotional offers to customer recency/frequency and verify campaign lift in subsequent monthly SQL window reports.
