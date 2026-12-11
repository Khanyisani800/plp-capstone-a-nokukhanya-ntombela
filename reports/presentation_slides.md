# End-to-End Retail & E-Commerce Analytics Capstone
**Stakeholder Presentation Deck** | Author: Nokukhanya Ntombela

---

## Slide 1: Business Problem & Analytical Objectives
* **Challenge:** Raw retail customer and order exports contain duplicate records, inconsistent text formatting, missing prices, and unsegmented spend data—obscuring true revenue drivers and retention risks.
* **Objective:** Build a reproducible Python + SQL analytics pipeline to audit data quality, track monthly revenue growth, segment customers via RFM, validate regional spend differences statistically, and recommend targeted commercial actions.

---

## Slide 2: Pipeline Architecture & Data Governance
* **Ingestion & Cleaning (`src/cleaning.py`):** Standardised text/ID casing, removed duplicate `order_id` rows (**0 duplicates** post-cleaning), imputed missing `unit_price` via category medians, capped 99th-percentile outliers, and logged every transformation in `cleaning_log`.
* **SQL Warehouse Layer (`sql/queries.sql`):** Executed 5 analytical queries covering `JOIN`, `GROUP BY`, `HAVING`, and a **window function** (`SUM(...) OVER` & `LAG(...)`) for cumulative revenue and month-over-month (MoM) growth.
* **Reporting Layer (`notebooks/03_analysis.ipynb` & `reports/`):** Exported `dashboard_overview.png`, `stakeholder_summary.xlsx`, and `executive_summary.md`.

---

## Slide 3: Executive KPI Scorecard
*(Exact figures synced with `reports/stakeholder_summary.xlsx` — `KPI_Scorecard` tab)*
* **Data Integrity:** `0` duplicate `order_id` rows post-cleaning; every row delta tracked in `Cleaning_Audit_Log`.
* **Revenue & Order Health:** Net valid revenue and Average Order Value (AOV) calculated strictly on valid orders (excluding `cancelled` and `returned` transactions).
* **Visual Overview:** See `reports/dashboard_overview.png` for category revenue concentration, RFM segment monetary totals, and cumulative revenue trajectory.

---

## Slide 4: SQL Revenue Trends & Window Function Insights
* **Regional & Category Concentration:** SQL `JOIN` + `GROUP BY` queries isolate net revenue and average line value across regions and product categories.
* **Cumulative & MoM Trajectory:** Using `SUM(monthly_revenue) OVER (ORDER BY order_month)` and `LAG(monthly_revenue) OVER (ORDER BY order_month)`, leadership can track cumulative revenue buildup alongside month-over-month percentage shifts rather than relying on isolated monthly snapshots.

---

## Slide 5: Customer Segmentation (RFM Analysis)
* **Methodology:** Scored every customer (1–4 quartiles) across **Recency** (days since last valid order), **Frequency** (distinct orders), and **Monetary** (total valid spend).
* **Actionable Tiers:**
  * **Champions / Loyal (`rfm_score >= 9`):** Highest repeat frequency and spend; core revenue anchors.
  * **At-Risk High Value (`r_score <= 2` & `f_score >= 3`):** Historically strong buyers whose recency has slipped—highest priority for win-back campaigns.
  * **New / Promising (`r_score >= 3` & `frequency == 1`):** Recent first-time buyers ready for second-order onboarding.
  * **Standard / Occasional & No Orders:** Lower-engagement cohorts suited for automated lifecycle nudges.

---

## Slide 6: Statistical Validation (Kruskal-Wallis Test)
* **Why Non-Parametric?** Retail customer monetary spend is right-skewed with high-value outliers, violating standard parametric ANOVA normality assumptions.
* **Test Applied:** **Kruskal-Wallis H-test** comparing customer monetary spend distributions across regions (`notebooks/03_analysis.ipynb`).
* **Decision Rule:** Where $p \ge 0.05$, regional spend differences are not statistically significant—meaning marketing budget performs better when allocated by **RFM customer behaviour** rather than geography alone.

---

## Slide 7: Strategic Recommendations & Commercial Tie-Back
1. **Win-Back & VIP Retention:** Launch targeted win-back offers for **At-Risk High Value** customers and loyalty perks for **Champions / Loyal** buyers instead of margin-eroding site-wide discounts.
2. **Inventory & Bundle Optimisation:** Protect stock availability in top-performing categories and attach cross-category bundles to convert **New / Promising** one-time buyers into repeat customers.
3. **Ongoing Audit & KPI Monitoring:** Run `src/cleaning.py` and the SQL window query monthly to verify zero duplicate ingestion and measure campaign lift in `stakeholder_summary.xlsx`.

---

## Slide 8: Repository Deliverables Checklist
* `src/cleaning.py` & `notebooks/01_cleaning.ipynb` — Zero-duplicate cleaning pipeline with full `cleaning_log`
* `sql/queries.sql` — 5 SQL queries including `JOIN`, `GROUP BY`, `HAVING`, and `OVER` / `LAG` window functions
* `notebooks/03_analysis.ipynb` — KPI scorecard, RFM segmentation, Kruskal-Wallis test & visual exports
* `reports/dashboard_overview.png` | `reports/stakeholder_summary.xlsx` | `reports/executive_summary.md` | `reports/presentation_slides.md`
