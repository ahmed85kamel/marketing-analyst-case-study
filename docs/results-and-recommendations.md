# Results & Recommendations — Marketing Analyst Case Study

Fictional store **NileSouq** (invented name), fully synthetic data (seed 42,
18 months, Jul 2025–Dec 2026). Portfolio case study, not marketing employment
experience. Every number below is computed by `analysis.py` from `data/`;
assumptions are labelled as assumptions, findings as findings.

## Headline findings
- Spend EGP 61.62M, net revenue EGP 229.59M, blended ROAS 3.73, blended CAC
  EGP 542, profit after ads EGP 7.68M over 18 months.
- The trend is the problem: CAC rose from EGP 443 (first 3 months) to EGP 633
  (last 3 months), +42.9%; ROAS fell 4.15 → 3.09; Nov and Dec 2026 were
  loss-making after ads (-EGP 533,931 and -EGP 516,303) despite the highest
  spend months.
- CAC decomposition (log): CPM inflation explains 49.6% of the CAC rise
  (CPM EGP 89.8 → 107.2, +19.4%), weaker session-to-new-customer conversion
  46.3% (1.80% → 1.53%), CTR decay 5.3%. AOV barely moved (EGP 1,549 → 1,513),
  so this is a media-cost and conversion-quality problem, not a basket problem.

## Channel economics (finding)
| Channel | Spend | ROAS | CAC | Profit after Ads | LTV:CAC | Return rate | Delivery |
|---|---|---|---|---|---|---|---|
| Influencers | 4.09M | 6.88 | 305 | +4.36M | 2.07 | 11.6% | 96.1% |
| TikTok | 9.43M | 4.07 | 432 | +2.07M | 1.22 | 16.6% | 91.0% |
| Snapchat | 5.29M | 4.03 | 436 | +1.05M | 1.20 | 16.0% | 90.4% |
| Google | 17.76M | 3.39 | 635 | +0.67M | 1.04 | 11.6% | 96.1% |
| Meta | 25.06M | 3.25 | 652 | **-0.47M** | **0.98** | 11.6% | 95.9% |

- Meta is the largest spender (40.7% of spend) and the only loss-making
  channel; its cohort gross profit per customer (EGP 640) never repays its
  CAC (EGP 652) in the observed window — payback: never. Google pays back in
  month 4; Influencers, TikTok and Snapchat inside month 0.
- Meta Prospecting CTR decayed 1.059% (first quarter) → 0.611% (last quarter),
  -42%, a classic creative-fatigue signature; monthly CTR fell every quarter
  from 1.075% (Jul 2025) to 0.594% (Dec 2026).
- TikTok/Snapchat look cheap (CPC EGP 6.82 / 7.65 vs Meta 10.22) and are
  profitable, but carry the operational tax: return rates 16.6% / 16.0% vs
  11.6% elsewhere, delivery 91.0% / 90.4% vs ~96%.
- COD delivery, TikTok vs Google: 84.4% (n=15,692) vs 91.4% (n=17,947),
  difference -7.0pp, 95% CI [-7.7pp, -6.3pp], z=-19.85, p<0.001. The gap is
  real in this dataset, not noise.
- Category trap: Electronics is 52.7% of net revenue at 20.0% margin;
  Beauty is 8.8% of revenue at 50.0% margin with 5.4% returns. Fashion
  returns hit 24.8%. Discount depth barely changes margin % in this sample
  (30.2% at 0% vs 30.2% at 25% discount) because margin is modelled on net
  revenue — flagged as a modelling limitation, not a finding to act on.

## Recommendations (each with its number)
1. **Shift budget out of Meta, in steps.** Move 10% of Meta spend
   (EGP 2.51M over an 18-month-equivalent budget) to Influencers+TikTok.
   Expected profit change +EGP 1.24M at observed profit-per-spend
   (Meta -0.019 vs destination +0.475 EGP per EGP). *Assumption:* constant
   returns; Influencers is small (EGP 4.09M spend), so cap the first step at
   10%, measure marginal CAC weekly, and stop if destination CAC rises >15%.
   20% / 30% shifts model +EGP 2.48M / +EGP 3.71M under the same assumption —
   treat as upper bounds, not forecasts.
2. **Refresh Meta Prospecting creative on a CTR trigger.** CTR fell from
   1.075% to 0.594% with no recovery month. Rule: rotate creative when
   4-week CTR drops 20% below its first-4-week baseline; in this data that
   trigger fires around Oct–Nov 2025 (0.949% vs 1.06% baseline) — a year
   earlier than the current run-rate implies anyone acted.
3. **Fix TikTok/Snapchat COD before scaling them.** Their profit is real but
   delivery is 90–91% vs 96%. A/B test below targets +3pp COD delivery;
   at TikTok COD volume (15,692 orders/18mo) +3pp ≈ 471 extra delivered
   orders per 18 months at TikTok AOV EGP 1,419 ≈ EGP 0.67M extra net
   revenue before margin. *Assumption:* AOV of recovered orders = channel AOV.
4. **Set a profitability floor per channel.** Pause/scale-down rule:
   LTV:CAC < 1.0 over a rolling 90-day cohort window (Meta sits at 0.98)
   or profit-per-spend < 0 for 2 consecutive months. Google (LTV:CAC 1.04,
   payback month 4) goes on watch, not pause.
5. **Rebalance category emphasis in creative and landing pages.** Beauty
   (50.0% margin, 5.4% returns) and Home & Living (38.0% margin) subsidise
   Electronics volume (20.0% margin). Test shifting catalog-campaign product
   weighting toward Beauty/Home sets; success metric = gross profit per
   1,000 sessions, not ROAS. Fashion needs a returns fix (24.8%) before more
   spend: size-guide and expectation-setting content first.
6. **Do not chase ROAS in November.** Nov 2026 spend EGP 5.87M produced
   ROAS 3.04 and -EGP 0.53M profit after ads. Cap seasonal spend growth at
   the rate CAC allows: with CAC +42.9% across the window, seasonal budgets
   need a profit-after-ads guardrail, not a revenue target.

## Proposed A/B test
- **Hypothesis:** a confirmation message/call within 2 hours for TikTok COD
  orders raises delivery rate from 84.4% to at least 87.4% (+3pp).
- **Design:** randomise TikTok COD orders 50/50, confirmation vs control.
- **Primary metric:** delivered share. Guardrails: return rate, support cost
  per order, time-to-delivery.
- **Sample size:** ≈2,113 orders per arm (α=0.05, power=0.80, two-proportion
  test). At ~872 TikTok COD orders/month in this data, ≈5 months — or widen
  to TikTok+Snapchat COD to shorten. *Assumption:* baseline and volume as observed.

## Findings vs assumptions
- Findings: all figures above computed from the synthetic sample.
- Assumptions: constant-returns budget scenarios; recovered-order AOV;
  LTV right-censoring (recent cohorts understate LTV); discount-margin
  relationship is a modelling simplification; no session-level attribution.
