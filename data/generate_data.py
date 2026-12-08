import os
import numpy as np
import pandas as pd

os.makedirs("data", exist_ok=True)
rng = np.random.default_rng(2026)

# 1. Users table (3,500 users)
n_users = 3500
channels = ["Referral", "Agent", "Search", "Social"]
users = pd.DataFrame({
    "user_id": range(1, n_users + 1),
    "phone_number": [f"+2547{rng.integers(10000000, 99999999)}" for _ in range(n_users)],
    "signup_date": (
        pd.to_datetime("2026-01-01")
        + pd.to_timedelta(rng.integers(0, 120, n_users), unit="D")
    ).strftime("%Y-%m-%d"),
    "county": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Kiambu"],
        n_users,
        p=[0.32, 0.18, 0.14, 0.14, 0.11, 0.11],
    ),
    "acquisition_channel": rng.choice(channels, n_users, p=[0.22, 0.25, 0.25, 0.28]),
})

# 2. Transactions table (15,000 base transactions + 45 duplicates)
n_txns = 15000
# Channel-weighted user sampling so Referral/Agent have higher activity
chan_weights = users["acquisition_channel"].map(
    {"Referral": 1.6, "Agent": 1.35, "Search": 1.0, "Social": 0.65}
).values
chan_probs = chan_weights / chan_weights.sum()

sampled_users = rng.choice(users["user_id"].values, size=n_txns, p=chan_probs)
user_chan_map = dict(zip(users["user_id"], users["acquisition_channel"]))
txn_chans = pd.Series(sampled_users).map(user_chan_map)

# Base lognormal amount (slightly higher mean for Referral/Agent)
base_mu = np.where(txn_chans.isin(["Referral", "Agent"]), 7.05, 6.65)
amounts = np.exp(base_mu + rng.normal(0, 0.85, n_txns)).round(0)

# Transaction dates across Jan 15 - Jun 30, 2026 (full 6 months)
txn_dates = (
    pd.to_datetime("2026-01-15")
    + pd.to_timedelta(rng.integers(0, 166, n_txns), unit="D")
).strftime("%Y-%m-%d")

txns = pd.DataFrame({
    "txn_id": [f"TX{i:06d}" for i in range(1, n_txns + 1)],
    "user_id": sampled_users,
    "txn_date": txn_dates,
    "product": rng.choice(
        ["Send Money", "Airtime", "Bill Pay", "Merchant Pay"],
        n_txns,
        p=[0.35, 0.28, 0.22, 0.15],
    ),
    "txn_type": rng.choice(
        ["Payment", "payment", "PAYMENT ", "Transfer", "transfer"], n_txns
    ),
    "amount": amounts.astype(str),
})

# Inject realistic data-quality issues
idx = rng.choice(n_txns, 290, replace=False)
txns.loc[idx[:90], "amount"] = np.nan
txns.loc[idx[90:120], "amount"] = "N/A"
txns.loc[idx[120:135], "amount"] = "250000"
txns.loc[idx[135:170], "txn_date"] = txns.loc[idx[135:170], "txn_date"].str.replace("-", "/")
txns.loc[idx[170:290], "product"] = txns.loc[idx[170:290], "product"].str.lower() + " "

# Add 45 duplicate rows
txns = pd.concat([txns, txns.sample(45, random_state=42)], ignore_index=True)

users.to_csv("data/users_raw.csv", index=False)
txns.to_csv("data/transactions_raw.csv", index=False)
print(f"Generated data/users_raw.csv ({len(users)} rows) and data/transactions_raw.csv ({len(txns)} rows).")
