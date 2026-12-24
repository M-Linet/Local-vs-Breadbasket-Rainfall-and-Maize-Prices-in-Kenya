-- First month, last month and number of missing months for each market.
SELECT market, MIN(month) AS first_month, MAX(month) AS last_month, COUNT(*) AS months,
       (CAST(SUBSTR(MAX(month), 1, 4) AS INT) - CAST(SUBSTR(MIN(month), 1, 4) AS INT)) * 12
       + CAST(SUBSTR(MAX(month), 6, 2) AS INT) - CAST(SUBSTR(MIN(month), 6, 2) AS INT)
       + 1 - COUNT(*) AS missing_months
FROM prices
GROUP BY market
ORDER BY missing_months DESC, market;
