# Marketing Analyst Case Study — Project Brief

## Concept
**Why is ROAS falling while ad spend keeps rising?**
A case study for **NileSouq**, a fictional Egyptian general e-commerce store
(invented name; fully synthetic, near-real data, disclosed as such everywhere)
advertising on Meta, Google, TikTok, Snapchat and Influencers. Sales grow
slowly while customer acquisition cost (CAC) climbs and profitability erodes.
Categories: Electronics, Fashion, Home & Living, Beauty, Sports. Primary
metrics: Profit after Ads and LTV:CAC; ROAS is a supporting metric.

## Business questions
1. Which channel/campaign brings genuinely profitable customers, and which
   brings good-looking sales with weak profit?
2. Why is CAC rising: pricier CPM, weaker CTR, weaker conversion, or lower AOV?
3. When does a new customer pay back (payback period), and what is LTV:CAC by
   channel and cohort?
4. Where should budget move from and to, by how much, and with what expected return?
5. Which products/categories deserve advertising, and which eat the budget?
6. What is the effect of discounts, returns and cash on delivery (COD) on true
   profit after ads?

## Data (synthetic, near-real)
- 18 months daily: campaigns and ads (impressions, clicks, spend, CPM, CPC, CTR).
- Sessions and orders: sessions, orders, revenue, discount, returns, payment
  method (COD/Card/Wallet), governorate.
- Customers: first order, repeat purchasing, monthly cohort, LTV.
- Products: categories, margin, returns.
- Planted, discoverable patterns: Ramadan and White Friday seasonality,
  creative fatigue, a superficially cheap channel with high returns, weaker
  cohorts as targeting expands, discounts that lift conversion and kill margin.
- Every dashboard number comes from the same sample; assumptions are documented
  in the README.

## Data modeling
Star schema: FactAdPerformance, FactOrders, FactSessions, DimDate, DimChannel,
DimCampaign, DimProduct, DimCustomer/Cohort, Targets.
One-to-many single-direction relationships, surrogate keys, a DAX date table,
and measures kept separately in _Measures.

## SQL
- Cleaning and quality checks: duplicates, missing values, illogical dates,
  reconciling platform spend with orders.
- Funnel from impression to order by channel.
- Cohort retention and cumulative LTV.
- Pareto analysis of campaigns and products.
- Daily anomaly detection in CAC and ROAS.

## Python analysis
- Data generation with a documented script and a fixed seed.
- EDA and decomposition of CAC change into CPM/CTR/conversion/AOV.
- A simple statistical test comparing two campaigns (two-proportion test)
  with a confidence interval.
- A simple model of budget-reallocation scenarios and their expected impact.

## DAX
Measure library: Spend, Revenue, ROAS, CAC, CPA, CTR, CPC, CPM, Conversion
Rate, AOV, Gross Profit, Profit after Ads, MER, LTV, LTV:CAC, Payback, New vs
Returning Revenue, YoY/MoM time intelligence, alert colors.

## Dashboard (modern visualization)
- Executive page: KPIs with sparklines, compared with target and prior period.
- Channels page: spend vs profit after ads, and a CAC × LTV scatter.
- Funnel and decomposition page: where the leak is and why CAC rose.
- Cohort page: retention heatmap and cumulative LTV.
- Decisions page: budget-reallocation scenario, recommendations with an owner,
  a date and a success measure.
- Dark mode, period/channel/category/governorate filters, KPI definitions in
  the footer.

## Results and recommendations
Every recommendation carries a number from the data: moving a share of budget
from one channel to another, stopping campaigns below a profitability
threshold, refreshing creative after the fatigue point, a minimum order value
instead of a blanket discount, and a proposed A/B test with a hypothesis,
success metric and approximate sample size.

## Honesty rules
- Invented store name; no real company names.
- Synthetic data disclosed everywhere; this is not marketing employment experience.
- No real market figures mixed into the project sample.
- Publishing on GitHub and LinkedIn only after the owner's review and approval
  of the exact text.
