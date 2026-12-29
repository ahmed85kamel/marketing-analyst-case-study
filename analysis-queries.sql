-- Marketing Analyst Case Study: SQL analysis (PostgreSQL)
-- Tables: FactAdPerformance, FactOrders, FactSessions, DimCampaign, DimCustomer

-- 1) Data quality checks
SELECT COUNT(*) AS orders, COUNT(DISTINCT order_id) AS distinct_orders,
       SUM(CASE WHEN net_revenue_egp < 0 THEN 1 ELSE 0 END) AS negative_revenue
FROM FactOrders;

SELECT COUNT(*) AS ad_rows, SUM(CASE WHEN spend_egp < 0 OR clicks > impressions THEN 1 ELSE 0 END) AS bad_rows
FROM FactAdPerformance;

-- 2) Monthly blended KPIs: spend, revenue, ROAS, CAC, profit after ads
WITH ads AS (
  SELECT DATE_TRUNC('month', date) AS month, SUM(spend_egp) AS spend
  FROM FactAdPerformance GROUP BY 1
), ords AS (
  SELECT DATE_TRUNC('month', order_date) AS month,
         SUM(net_revenue_egp) AS revenue, SUM(gross_profit_egp) AS gross_profit,
         COUNT(*) AS orders
  FROM FactOrders GROUP BY 1
), newc AS (
  SELECT DATE_TRUNC('month', first_order_date) AS month, COUNT(*) AS new_customers
  FROM DimCustomer GROUP BY 1
)
SELECT a.month, a.spend, o.revenue, o.revenue / a.spend AS roas,
       a.spend / n.new_customers AS cac, o.gross_profit - a.spend AS profit_after_ads
FROM ads a JOIN ords o USING (month) JOIN newc n USING (month)
ORDER BY a.month;

-- 3) Channel economics: cheap clicks vs real profit
WITH ads AS (
  SELECT channel, SUM(spend_egp) AS spend, SUM(impressions) AS impressions, SUM(clicks) AS clicks
  FROM FactAdPerformance GROUP BY 1
), ords AS (
  SELECT channel, COUNT(*) AS orders, SUM(net_revenue_egp) AS revenue,
         SUM(gross_profit_egp) AS gross_profit, AVG(returned::int) AS return_rate,
         AVG(delivered::int) AS delivery_rate
  FROM FactOrders GROUP BY 1
), newc AS (
  SELECT acquisition_channel AS channel, COUNT(*) AS new_customers
  FROM DimCustomer GROUP BY 1
)
SELECT a.channel, a.spend, a.clicks::numeric / a.impressions AS ctr,
       o.revenue / a.spend AS roas, a.spend / n.new_customers AS cac,
       o.gross_profit - a.spend AS profit_after_ads, o.return_rate, o.delivery_rate
FROM ads a JOIN ords o USING (channel) JOIN newc n USING (channel)
ORDER BY profit_after_ads DESC;

-- 4) Funnel by channel
SELECT s.channel, SUM(s.sessions) AS sessions,
       (SELECT COUNT(*) FROM FactOrders o WHERE o.channel = s.channel) AS orders,
       (SELECT COUNT(*) FROM FactOrders o WHERE o.channel = s.channel)::numeric
         / SUM(s.sessions) AS session_conversion
FROM FactSessions s GROUP BY s.channel;

-- 5) Cohort retention: share of cohort ordering again in month +k
WITH cohort AS (
  SELECT customer_id, DATE_TRUNC('month', first_order_date) AS cohort_month FROM DimCustomer
), activity AS (
  SELECT c.cohort_month, c.customer_id,
         (EXTRACT(YEAR FROM o.order_date) - EXTRACT(YEAR FROM c.cohort_month)) * 12
         + EXTRACT(MONTH FROM o.order_date) - EXTRACT(MONTH FROM c.cohort_month) AS month_offset
  FROM cohort c JOIN FactOrders o USING (customer_id)
  WHERE o.net_revenue_egp > 0
)
SELECT cohort_month, month_offset, COUNT(DISTINCT customer_id) AS active_customers
FROM activity GROUP BY 1, 2 ORDER BY 1, 2;

-- 6) Category profit after ads (spend allocated by revenue share as a first pass)
SELECT category, COUNT(*) AS orders, SUM(net_revenue_egp) AS revenue,
       SUM(gross_profit_egp) AS gross_profit, AVG(returned::int) AS return_rate,
       AVG(discount_pct) AS avg_discount
FROM FactOrders GROUP BY category ORDER BY gross_profit DESC;

-- 7) Campaign Pareto: top campaigns by spend and their CTR trend
SELECT c.campaign_name, SUM(a.spend_egp) AS spend,
       SUM(a.clicks)::numeric / SUM(a.impressions) AS ctr
FROM FactAdPerformance a JOIN DimCampaign c USING (campaign_id)
GROUP BY c.campaign_name ORDER BY spend DESC;
