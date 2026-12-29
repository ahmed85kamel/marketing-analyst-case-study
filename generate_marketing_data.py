"""Generate synthetic near-real marketing data for a fictional Egyptian general e-commerce store.

Run in VS Code:  python generate_marketing_data.py
Outputs CSVs into ./data . All data is synthetic; patterns are planted and documented.
"""
import os
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(OUT, exist_ok=True)

dates = pd.date_range("2025-07-01", "2026-12-31", freq="D")  # 18 months
channels = ["Meta", "Google", "TikTok", "Snapchat", "Influencers"]
campaign_types = ["Prospecting", "Retargeting", "Catalog", "Seasonal", "Creators"]
categories = {
    "Electronics":   {"margin": 0.20, "return": 0.06, "aov": 4200, "repeat": 0.10},
    "Fashion":       {"margin": 0.44, "return": 0.22, "aov": 950,  "repeat": 0.28},
    "Home & Living": {"margin": 0.38, "return": 0.09, "aov": 1600, "repeat": 0.16},
    "Beauty":        {"margin": 0.50, "return": 0.05, "aov": 650,  "repeat": 0.42},
    "Sports":        {"margin": 0.36, "return": 0.12, "aov": 1300, "repeat": 0.20},
}
governorates = ["Cairo", "Giza", "Alexandria", "Dakahlia", "Sharqia", "Gharbia", "Qalyubia", "Other"]
gov_w = [0.34, 0.22, 0.11, 0.07, 0.07, 0.06, 0.06, 0.07]

def seasonality(d):
    s = 1.0
    if d.month in (2, 3):      # Ramadan window approx
        s *= 1.18
    if d.month == 11:          # White Friday
        s *= 1.45
    if d.month == 12:
        s *= 1.12
    if d.dayofweek in (4, 5):  # Fri/Sat weekend in Egypt
        s *= 1.08
    return s

# ---------- Campaigns ----------
campaigns = []
cid = 1
for ch in channels:
    for ct in campaign_types:
        if ch == "Influencers" and ct not in ("Creators", "Seasonal"):
            continue
        campaigns.append({"campaign_id": cid, "channel": ch, "campaign_type": ct,
                          "campaign_name": f"{ch} - {ct}"})
        cid += 1
dim_campaign = pd.DataFrame(campaigns)

# ---------- Daily ad performance ----------
# Planted patterns:
#  - Spend grows ~2.2%/month; CPM inflates, Meta CTR decays (creative fatigue).
#  - TikTok/Snapchat cheap clicks, weaker conversion, higher returns/COD failure (in orders).
base_spend = {"Meta": 14250, "Google": 10125, "TikTok": 5400, "Snapchat": 3000, "Influencers": 4050}
base_cpm = {"Meta": 95, "Google": 140, "TikTok": 55, "Snapchat": 48, "Influencers": 180}
base_ctr = {"Meta": 0.011, "Google": 0.028, "TikTok": 0.009, "Snapchat": 0.007, "Influencers": 0.014}
rows = []
for i, d in enumerate(dates):
    month_idx = i / 30.44
    for _, c in dim_campaign.iterrows():
        ch = c["channel"]
        share = {"Prospecting": .42, "Retargeting": .20, "Catalog": .23, "Seasonal": .15, "Creators": 1.0}[c["campaign_type"]]
        spend = base_spend[ch] * share * (1.038 ** month_idx) * seasonality(d) * rng.lognormal(0, 0.12)
        cpm = base_cpm[ch] * (1.012 ** month_idx) * rng.lognormal(0, 0.08)
        impressions = spend / cpm * 1000
        ctr = base_ctr[ch] * rng.lognormal(0, 0.10)
        if ch == "Meta" and c["campaign_type"] == "Prospecting":
            ctr *= max(0.55, 1 - 0.028 * month_idx)  # creative fatigue
        clicks = impressions * ctr
        rows.append({"date": d.date(), "campaign_id": c["campaign_id"], "channel": ch,
                     "impressions": int(impressions), "clicks": int(clicks),
                     "spend_egp": round(spend, 2)})
fact_ads = pd.DataFrame(rows)

# ---------- Customers & orders ----------
# New customers per month grow, but cohort quality weakens as targeting expands.
cust_rows, order_rows = [], []
cust_id, order_id = 1, 1
channel_mix_start = np.array([0.38, 0.27, 0.14, 0.08, 0.13])
channel_mix_end   = np.array([0.30, 0.22, 0.24, 0.13, 0.11])  # shift to cheap channels
conv_quality = {"Meta": 1.0, "Google": 1.15, "TikTok": 0.72, "Snapchat": 0.66, "Influencers": 0.95}
for m in range(18):
    month_start = pd.Timestamp("2025-07-01") + pd.DateOffset(months=m)
    days_in_month = month_start.days_in_month
    mix = channel_mix_start + (channel_mix_end - channel_mix_start) * (m / 17)
    n_new = int(5200 * (1.018 ** m) * (1.35 if month_start.month == 11 else 1.0))
    for _ in range(n_new):
        ch = rng.choice(channels, p=mix / mix.sum())
        cat = rng.choice(list(categories), p=[0.24, 0.26, 0.20, 0.18, 0.12])
        first_date = month_start + pd.Timedelta(days=int(rng.integers(0, days_in_month)))
        cust_rows.append({"customer_id": cust_id, "acquisition_channel": ch,
                          "first_order_date": first_date.date(), "cohort_month": month_start.strftime("%Y-%m")})
        # orders over following months; repeat probability decays, weaker for cheap channels
        n_orders = 1 + rng.poisson(categories[cat]["repeat"] * 2.2 * conv_quality[ch] * max(0.55, 1 - 0.022 * m))
        for k in range(n_orders):
            if k == 0:
                odate = first_date
            else:
                odate = first_date + pd.Timedelta(days=int(rng.gamma(2.0, 35)))
                if odate > dates[-1]:
                    continue
            aov = categories[cat]["aov"] * rng.lognormal(0, 0.45)
            discount = rng.choice([0, 0.05, 0.10, 0.15, 0.25], p=[0.45, 0.20, 0.18, 0.11, 0.06])
            revenue = aov * (1 - discount)
            ret_p = categories[cat]["return"] * (1.45 if ch in ("TikTok", "Snapchat") else 1.0)
            returned = rng.random() < ret_p
            pay = rng.choice(["COD", "Card", "Wallet"], p=[0.58, 0.30, 0.12] if ch in ("TikTok", "Snapchat") else [0.45, 0.38, 0.17])
            delivered = not (pay == "COD" and rng.random() < (0.16 if ch in ("TikTok", "Snapchat") else 0.09))
            net_revenue = 0 if (returned or not delivered) else revenue
            order_rows.append({
                "order_id": order_id, "customer_id": cust_id, "order_date": odate.date(),
                "channel": ch, "category": cat, "governorate": rng.choice(governorates, p=gov_w),
                "is_new_customer": k == 0, "gross_revenue_egp": round(revenue, 2),
                "discount_pct": discount, "returned": returned, "delivered": delivered,
                "payment_method": pay, "net_revenue_egp": round(net_revenue, 2),
                "gross_profit_egp": round(net_revenue * categories[cat]["margin"], 2)})
            order_id += 1
        cust_id += 1

dim_customer = pd.DataFrame(cust_rows)
fact_orders = pd.DataFrame(order_rows)

# ---------- Sessions (daily, by channel) ----------
sess_rows = []
clicks_by = fact_ads.groupby(["date", "channel"])["clicks"].sum().reset_index()
for _, r in clicks_by.iterrows():
    sess_rows.append({"date": r["date"], "channel": r["channel"],
                      "sessions": int(r["clicks"] * rng.uniform(0.82, 0.95))})
fact_sessions = pd.DataFrame(sess_rows)

dim_channel = pd.DataFrame({"channel": channels})
dim_product = pd.DataFrame([{"category": k, "typical_margin_pct": v["margin"],
                             "typical_return_rate": v["return"]} for k, v in categories.items()])

for name, df in [("FactAdPerformance", fact_ads), ("FactOrders", fact_orders),
                 ("FactSessions", fact_sessions), ("DimCampaign", dim_campaign),
                 ("DimCustomer", dim_customer), ("DimChannel", dim_channel),
                 ("DimProduct", dim_product)]:
    df.to_csv(os.path.join(OUT, name + ".csv"), index=False)
    print(name, len(df))

spend = fact_ads["spend_egp"].sum(); rev = fact_orders["net_revenue_egp"].sum()
new_cust = len(dim_customer)
print(f"Spend EGP {spend:,.0f} | Net revenue EGP {rev:,.0f} | Blended ROAS {rev/spend:.2f}")
print(f"New customers {new_cust:,} | Blended CAC EGP {spend/new_cust:,.0f}")
print(f"Gross profit EGP {fact_orders['gross_profit_egp'].sum():,.0f} | Profit after ads EGP {fact_orders['gross_profit_egp'].sum()-spend:,.0f}")
