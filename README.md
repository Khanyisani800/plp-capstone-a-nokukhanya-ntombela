# Track A Data Analytics Capstone

## 1. Project Brief (Phase 1: Ask)

### Primary Stakeholder
* **Role & Team:** [Name or title of primary stakeholder, e.g., Head of Operations / Commercial & Customer Experience Lead]
* **Context:** [One or two sentences explaining who owns the business area in Track A and why this analysis is needed now.]

### Business Problem & Decision
* **Business Problem:** [State the operational, financial, or customer issue in the Track A dataset that has not yet been analysed systematically.]
* **Decision to Be Made:** [State the concrete action or decision the stakeholder will make from your findings—for example, whether to reallocate budget, change a workflow rule, or target specific segments.]

### Analytical Questions
1. **Question 1 (Overview & Trend):** [Specific, measurable question tied to the stakeholder's decision.]
2. **Question 2 (Breakdown & Comparison):** [Specific question comparing categories, channels, regions, or segments.]
3. **Question 3 (Bottlenecks, Exceptions & Drivers):** [Specific question investigating delays, drop-offs, anomalies, errors, or cost drivers.]
4. **Question 4 (Segment Comparison & Statistical Test):** [Specific question testing whether a meaningful difference exists across groups or time periods.]
5. **Question 5 (Action & Prioritisation):** [Specific question showing where targeted intervention will have the highest impact.]

### Success Criteria
* **Analytical Completeness:** All 3–5 analytical questions above are answered using reproducible SQL and Python workflows, supported by a six-dimension data-quality audit, a cleaning log, and at least one interpreted statistical test.
* **Decision Readiness:** Delivers clear, quantified recommendations and honest data limitations so the stakeholder can act confidently.
* **Measurable Target:** [Define a concrete benchmark—for example, identifying the top drivers behind X% of volume/cost or setting a baseline KPI target to monitor after rollout.]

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
* **BI Dashboard & Spreadsheet:** [Looker Studio / Power BI / Tableau], Microsoft Excel (`reports/stakeholder_summary.xlsx`)
* **Version Control & Notebooks:** Git, GitHub, [Google Colab / Jupyter Notebook / VS Code]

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
