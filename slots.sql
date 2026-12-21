WITH totals AS (
  SELECT slot, COUNT(*) AS orders,
         SUM(CASE WHEN minutes > 30 THEN 1 ELSE 0 END) AS late
  FROM orders
  GROUP BY slot
)
SELECT slot, orders, late, ROUND(100.0 * late / orders, 1) AS late_pct
FROM totals
ORDER BY late_pct DESC, slot;
