-- Months where a market's price comes from a different maize series than the month before.
WITH ordered AS (
    SELECT market, month, commodity, kes_kg,
           LAG(commodity) OVER (PARTITION BY market ORDER BY month) AS previous_series,
           LAG(kes_kg)    OVER (PARTITION BY market ORDER BY month) AS previous_price
    FROM prices
)
SELECT market, month, previous_series, commodity AS new_series,
       ROUND(100.0 * (kes_kg / previous_price - 1), 1) AS pct_change
FROM ordered
WHERE previous_series IS NOT NULL AND commodity <> previous_series
ORDER BY market, month;
