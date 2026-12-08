import hashlib
import numpy as np
import pandas as pd


def clean_fintech_data(users_raw, txns_raw, salt="pesapap_kdpa_2026"):
  """Clean and pseudonymise PesaPap raw users and transactions tables.

  Steps:
  1. Pseudonymise phone_number via salted SHA-256 into user_hash and drop raw
     PII.
  2. Deduplicate transactions on txn_id.
  3. Standardize product and txn_type casing/whitespace.
  4. Coerce amount to numeric and impute missing/invalid values with the
     median.
  5. Standardize txn_date and signup_date to ISO datetime (YYYY-MM-DD).
  6. Flag IQR-based amount outliers (is_outlier) and pre-signup anomalies.

  Returns:
      tuple: (clean_users, clean_txns, cleaning_log)
  """
  log = []

  # 1. Pseudonymise PII in users table
  clean_users = users_raw.copy()
  clean_users["user_hash"] = clean_users["phone_number"].apply(
      lambda p: hashlib.sha256(f"{salt}:{p}".encode()).hexdigest()[:16]
  )
  clean_users = clean_users.drop(columns=["phone_number"])
  clean_users["signup_date"] = pd.to_datetime(clean_users["signup_date"])
  log.append(
      f"Pseudonymised {len(clean_users)} phone numbers via salted SHA-256 and"
      " dropped raw phone_number column."
  )

  # 2. Deduplicate transactions
  init_rows = len(txns_raw)
  clean_txns = txns_raw.drop_duplicates(subset=["txn_id"]).copy()
  dups = init_rows - len(clean_txns)
  log.append(
      f"Removed {dups} duplicate transactions on txn_id ({len(clean_txns)}"
      " unique remaining)."
  )

  # 3. Standardize text fields
  clean_txns["product"] = clean_txns["product"].astype(str).str.strip().str.title()
  clean_txns["txn_type"] = (
      clean_txns["txn_type"].astype(str).str.strip().str.title()
  )
  log.append("Standardized product and txn_type casing and whitespace.")

  # 4. Coerce amount and impute missing/invalid values with median
  num_amt = pd.to_numeric(clean_txns["amount"], errors="coerce")
  clean_txns["amount_imputed"] = num_amt.isna()
  med_amt = float(num_amt.median())
  clean_txns["amount"] = num_amt.fillna(med_amt)
  imp_cnt = int(clean_txns["amount_imputed"].sum())
  log.append(
      f"Imputed {imp_cnt} missing/invalid amounts with median (KES"
      f" {med_amt:,.0f})."
  )

  # 5. Standardize txn_date to ISO datetime
  clean_txns["txn_date"] = pd.to_datetime(
      clean_txns["txn_date"].astype(str).str.replace("/", "-")
  )
  log.append("Converted slash-formatted txn_date strings to ISO datetime.")

  # 6. Flag IQR outliers
  q1 = float(clean_txns["amount"].quantile(0.25))
  q3 = float(clean_txns["amount"].quantile(0.75))
  upper_fence = q3 + 1.5 * (q3 - q1)
  clean_txns["is_outlier"] = clean_txns["amount"] > upper_fence
  out_cnt = int(clean_txns["is_outlier"].sum())
  log.append(
      f"Flagged {out_cnt} statistical outliers above upper IQR fence (KES"
      f" {upper_fence:,.2f})."
  )

  # 7. Flag pre-signup transactions
  merged_dates = clean_txns[["user_id", "txn_date"]].merge(
      clean_users[["user_id", "signup_date"]], on="user_id", how="left"
  )
  clean_txns["is_pre_signup"] = (
      merged_dates["txn_date"] < merged_dates["signup_date"]
  ).values
  pre_cnt = int(clean_txns["is_pre_signup"].sum())
  log.append(
      f"Flagged {pre_cnt} pre-signup transactions (txn_date < signup_date)"
      " for downstream filtering."
  )

  return clean_users, clean_txns, log
