-- ============================================================================
-- PesaPap Track B Capstone: Analytical SQL Queries (SQLite)
-- ============================================================================

-- Q1: Platform Overview & Pre-Signup Anomaly Summary
SELECT
    COUNT(*) AS total_txns,
    COUNT(DISTINCT user_id) AS active_users,
    SUM(CASE WHEN is_pre_signup = 0 THEN 1 ELSE 0 END) AS valid_post_signup_txns,
    SUM(CASE WHEN is_outlier = 0 THEN amount ELSE 0 END) AS organic_volume_kes,
    SUM(amount) AS gross_volume_kes
FROM transactions;

-- Q2 (JOIN + GROUP BY + HAVING): Acquisition Channel Performance
-- Which acquisition channels exceed 2,000 transactions, and how do their
-- active users, transaction volume, and average transaction value compare?
SELECT
    u.acquisition_channel,
    COUNT(DISTINCT u.user_id) AS registered_users,
    COUNT(DISTINCT t.user_id) AS active_users,
    COUNT(t.txn_id) AS txn_count,
    SUM(t.amount) AS total_volume_kes,
    ROUND(AVG(t.amount), 2) AS avg_txn_value_kes
FROM users u
JOIN transactions t ON u.user_id = t.user_id
WHERE t.is_outlier = 0
GROUP BY u.acquisition_channel
HAVING COUNT(t.txn_id) >= 2000
ORDER BY total_volume_kes DESC;

-- Q3 (JOIN + Window Function RANK): County Ranking by Organic Revenue
-- How do Kenyan counties rank by organic transaction volume and spend per active user?
SELECT
    u.county,
    COUNT(DISTINCT t.user_id) AS active_users,
    COUNT(t.txn_id) AS txn_count,
    SUM(t.amount) AS organic_volume_kes,
    ROUND(1.0 * SUM(t.amount) / COUNT(DISTINCT t.user_id), 2) AS avg_spend_per_user,
    RANK() OVER (ORDER BY SUM(t.amount) DESC) AS revenue_rank
FROM users u
JOIN transactions t ON u.user_id = t.user_id
WHERE t.is_outlier = 0
GROUP BY u.county
ORDER BY revenue_rank;

-- Q4 (CASE WHEN): Product Mix & Transaction Value Tier Breakdown
-- How is organic revenue split across products and transaction size tiers?
SELECT
    product,
    CASE
        WHEN amount >= 2000 THEN 'High (>= KES 2,000)'
        WHEN amount >= 500 THEN 'Medium (KES 500-1,999)'
        ELSE 'Micro (< KES 500)'
    END AS value_tier,
    COUNT(*) AS txn_count,
    SUM(amount) AS total_volume_kes
FROM transactions
WHERE is_outlier = 0
GROUP BY product, value_tier
ORDER BY total_volume_kes DESC;

-- Q5 (CTE + LAG + Running Total Window): Monthly Revenue & MoM Growth
-- What is the monthly organic transaction volume, MoM growth %, and cumulative revenue?
WITH monthly_stats AS (
    SELECT
        strftime('%Y-%m', txn_date) AS txn_month,
        COUNT(*) AS txn_count,
        COUNT(DISTINCT user_id) AS active_users,
        SUM(amount) AS revenue_kes
    FROM transactions
    WHERE is_outlier = 0
    GROUP BY txn_month
)
SELECT
    txn_month,
    txn_count,
    active_users,
    revenue_kes,
    LAG(revenue_kes) OVER (ORDER BY txn_month) AS prev_month_kes,
    ROUND(100.0 * (revenue_kes - LAG(revenue_kes) OVER (ORDER BY txn_month))
          / LAG(revenue_kes) OVER (ORDER BY txn_month), 1) AS mom_growth_pct,
    SUM(revenue_kes) OVER (ORDER BY txn_month) AS cumulative_revenue_kes
FROM monthly_stats
ORDER BY txn_month;

-- Q6 (JOIN + Window Function): Top 10 Pseudonymised Users by Organic Spend
-- Which pseudonymised users (user_hash) generate the highest organic spend?
SELECT
    u.user_hash,
    u.county,
    u.acquisition_channel,
    COUNT(t.txn_id) AS txn_count,
    SUM(t.amount) AS total_spend_kes,
    RANK() OVER (ORDER BY SUM(t.amount) DESC) AS spend_rank
FROM transactions t
JOIN users u ON t.user_id = u.user_id
WHERE t.is_outlier = 0
GROUP BY u.user_hash, u.county, u.acquisition_channel
ORDER BY spend_rank
LIMIT 10;
