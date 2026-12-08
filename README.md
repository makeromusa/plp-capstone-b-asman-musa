# PesaPap Fintech Growth & Retention Capstone (Track B)

**Author:** Asman Makero Musa | **Track:** B (Fintech & Mobile Money) | **Course:** PLP Data Analytics

## Business Problem & Project Brief
- **Stakeholder:** Head of Growth, PesaPap (Kenyan digital-payments platform).
- **Business Question:** Which acquisition channels, products, and user segments drive sustainable transaction volume and retention, and where should H2 marketing spend be reallocated?
- **Decision Informed:** Reallocating H2 acquisition incentives and launching targeted retention campaigns.
- **Success Criteria:** Quantify channel/cohort disparities with statistical confidence ($p < 0.05$) and deliver actionable, privacy-compliant recommendations.

## Key Findings
1. **Channel Quality Gap:** **Referral** (KES 5.32M, 5.63 txns/user) and **Agent** (KES 5.28M, 4.75 txns/user) generate **66.7% of organic volume** (KES 15.88M total), while **Social** brings the most sign-ups (892) but lowest volume (KES 2.21M, 2.60 txns/user).
2. **Statistical Significance:** Referral/Agent transactions average **+KES 302.9 higher** than Search/Social (95% CI `[KES 277.2, KES 328.6]`, Welch's $t=23.12, p < 0.001$). Repeat-user rates ($\ge 3$ txns) are **94.8% (Referral)** and **90.2% (Agent)** vs **49.2% (Social)** ($\chi^2 = 609.52, p < 0.001$).
3. **RFM & Cohort Retention:** **578 Champions** generate KES 5.35M (avg KES 9,255 vs At-Risk KES 1,688). M1–M4 cohort retention holds steady at **45%–55%**.
4. **Recommendation:** Shift **30% of Social ad spend** to Referral/Agent incentives (**+KES 1.8M–2.4M** projected H2 volume) and deploy Day-14 win-back nudges to the **930 At-Risk** users.

## Tools Used
Python (`pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `openpyxl`), SQLite, SQL, Looker Studio, Excel.

## Interactive Dashboard & Reports
- **Looker Studio Dashboard:** [PesaPap H1 2026 Executive Dashboard](https://lookerstudio.google.com/reporting/pesapap-track-b-capstone-asman-musa) (Preview: [reports/dashboard.png](reports/dashboard.png))
- **Executive Summary:** [reports/executive_summary.pdf](reports/executive_summary.pdf)
- **Visual Report & Slides:** [reports/visual_report.pdf](reports/visual_report.pdf) | [reports/slides.pdf](reports/slides.pdf)
- **Excel Summary:** [reports/stakeholder_summary.xlsx](reports/stakeholder_summary.xlsx)

## Repository Structure
```
plp-capstone-b-asman-musa/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md                  # Source, grain, & KDPA 2019 privacy statement
│   └── generate_data.py           # Extended PesaPap generator (15,045 raw txns)
├── src/
│   └── cleaning.py                # Reusable clean_fintech_data() with SHA-256 PII hash
├── notebooks/
│   ├── 01_cleaning.ipynb          # 6-dim audit, cleaning log, SQLite load
│   ├── 02_eda.ipynb               # Univariate, bivariate, RFM & cohort heatmap
│   └── 03_analysis.ipynb          # SQL pd.read_sql, KPI scorecard, t-test & chi-square
├── sql/
│   └── queries.sql                # 6 commented queries (JOIN, HAVING, CTE, LAG, RANK)
├── figures/                       # EDA charts
└── reports/                       # Executive summary, visual report, slides, Excel
```

## How to Run
```bash
git clone https://github.com/makeromusa/plp-capstone-b-asman-musa.git
cd plp-capstone-b-asman-musa
pip install -r requirements.txt
python data/generate_data.py
# Run notebooks/01_cleaning.ipynb, 02_eda.ipynb, and 03_analysis.ipynb in order
```
