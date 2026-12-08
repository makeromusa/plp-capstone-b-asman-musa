# Data Documentation & Ethics Statement (Track B: PesaPap)

## Data Source, Licence & Access
- **Source:** Synthetic extended PesaPap Mobile Money & Digital Payments generator (`data/generate_data.py`, seed `2026`), modeled on Kenyan fintech transaction ledgers.
- **Licence:** MIT / Educational Open Data (PLP Academy Cohort 7 Capstone).
- **Date Generated / Accessed:** December 7, 2026.
- **Reproduction:** Run `python data/generate_data.py` from the repository root to generate `data/users_raw.csv` (3,500 rows) and `data/transactions_raw.csv` (15,045 raw rows).

## Table Grain & Fields Used
| Table | Grain | Key Fields |
| :--- | :--- | :--- |
| `users` | 1 row = 1 registered user | `user_id` (PK), `user_hash`, `signup_date`, `county`, `acquisition_channel` |
| `transactions` | 1 row = 1 transaction | `txn_id` (PK), `user_id` (FK), `txn_date`, `product`, `txn_type`, `amount`, `amount_imputed`, `is_outlier`, `is_pre_signup` |

## Ethics and Privacy Statement (Kenya Data Protection Act 2019 / Section 3.23)
1. **Personal / Sensitive Fields Identified:** Raw `phone_number` (Kenyan MSISDNs) and user-level transaction histories constitute personal identifiable data.
2. **Pseudonymisation & Removal:** In `src/cleaning.py`, `phone_number` is irreversibly pseudonymised into a 16-character salted SHA-256 hash (`user_hash`), and the raw `phone_number` column is dropped before saving clean tables or loading SQLite.
3. **Output Protection:** All published reports (`reports/`), dashboards, and SQL summaries contain only aggregated metrics or hashed identifiers—no individual can be re-identified from any committed output. Raw CSVs and `.db` files are excluded via `.gitignore`.
