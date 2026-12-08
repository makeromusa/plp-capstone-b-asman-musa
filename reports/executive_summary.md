# PesaPap Fintech Growth & Retention Capstone: Executive Summary

**Prepared for:** Head of Growth, PesaPap | **Author:** Asman Makero Musa | **Date:** December 2026

## The Big Idea
PesaPap generated **KES 15.88M** in organic transaction volume across **3,391 active users** in H1 2026, but acquisition volume is misleading: **Social** brings the largest share of sign-ups (28.2%), yet **Referral** and **Agent** users transact more than twice as often and generate **66.7% of all organic revenue**. Reallocating marketing spend from low-retention Social ads toward Referral incentives and Agent onboarding can unlock **+KES 1.8M–2.4M in incremental half-year volume**.

## Key Findings
1. **Channel Quality Gap:** Referral (KES 5.32M, 5.63 txns/user) and Agent (KES 5.28M, 4.75 txns/user) drive **66.7%** of organic revenue, whereas Social (KES 2.21M, 2.60 txns/user) trails despite having the most registered users (892).
2. **Statistical Proof:** Referral/Agent transactions average **+KES 302.9 higher** than Search/Social (KES 1,255.3 vs KES 952.4; 95% CI `[KES 277.2, KES 328.6]`, Welch's $t=23.12, p < 0.001$). Repeat-user rates ($\ge 3$ txns) are **94.8%** for Referral and **90.2%** for Agent vs **49.2%** for Social ($\chi^2 = 609.52, p < 0.001$).
3. **RFM Value Concentration:** **578 Champions** (17.1% of active users) generate **KES 5.35M** (33.7% of revenue, avg KES 9,255), while **930 At-Risk users** average just KES 1,688.
4. **Cohort Retention & Product Mix:** Month-1 to Month-4 cohort retention holds steady at **45%–55%**. **Send Money** (KES 5.56M) and **Airtime** (KES 4.44M) anchor daily usage, while **Nairobi** leads counties at **KES 5.08M** (32.0% share).
5. **Data Quality & Privacy:** Cleaning purged **45 duplicates**, imputed **120 missing amounts**, isolated **1,015 IQR outliers** (including 15 KES 250k spikes), flagged **4,193 pre-signup timestamp anomalies**, and pseudonymised **3,500 phone numbers** via salted SHA-256.

## Recommendations & Quantified Business Impact
1. **Shift 30% of Social Ad Budget to Referral & Agent Incentives:** Offering a KES 150 airtime reward per referred user who completes 3+ transactions shifts acquisition toward high-LTV channels (94.8% repeat rate), projected to add **+KES 1.8M–2.4M** in 6-month organic volume.
2. **Launch Automated Day-14 Win-Back Nudges for Social & At-Risk Cohorts:** Target the **930 At-Risk** and **1,103 Needs-Attention** users with micro-bill-pay cashback prompts to lift repeat rates from 49.2% toward 65%+.
3. **Engineering Timestamp & AML Audit:** Resolve the 27.9% pre-signup date mismatch between auth and ledger services, and route the 15 KES 250,000 spikes for AML review.

## Limitations
- Observational data demonstrates strong channel association, not direct causation (user intent may confound Referral vs Social).
- Dataset omits Customer Acquisition Cost (CAC), net take-rate margins, and competitor promo timing.
