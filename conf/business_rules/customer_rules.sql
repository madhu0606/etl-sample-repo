-- version: 1.0
SELECT
  *,
  CASE WHEN age >= 18 THEN 'ADULT' ELSE 'MINOR' END AS age_group,
  CASE WHEN balance < 0 THEN 'NEGATIVE' ELSE 'POSITIVE' END AS balance_flag
FROM input
