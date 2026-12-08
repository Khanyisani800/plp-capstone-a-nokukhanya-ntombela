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
* *Update after completing Phases 3–5:*
  * **Finding 1:** [Headline takeaway + exact figure from the analysis.]
  * **Finding 2:** [Second key pattern across segments, categories, or time.]
  * **Finding 3:** [Statistical test result and practical business meaning.]
  * **Key Recommendations:** [Summary of specific, quantified actions and expected business impact.]
  * **Limitations:** [Key data gaps, assumptions, or scope constraints.]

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
