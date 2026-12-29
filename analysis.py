"""Marketing Analyst case study — Python analysis.

Run in VS Code:  python analysis.py
Loads ./data CSVs (fully synthetic, fictional Egyptian general e-commerce store),
writes CSVs + summary.md + dashboard_aggregates.json into ./outputs .
Every number is computed from the single generated dataset; nothing is hard-coded
except the validated reconciliation totals used as an assertion check.
"""
import json
import math
import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(BASE, "outputs")
os.makedirs(OUT, exist_ok=True)

ads = pd.read_csv(os.path.join(DATA, "FactAdPerformance.csv"), parse_dates=["date"])
orders = pd.read_csv(os.path.join(DATA, "FactOrders.csv"), parse_dates=["order_date"])
sessions = pd.read_csv(os.path.join(DATA, "FactSessions.csv"), parse_dates=["date"])
customers = pd.read_csv(os.path.join(DATA, "DimCustomer.csv"), parse_dates=["first_order_date"])
campaigns = pd.read_csv(os.path.join(DATA, "DimCampaign.csv"))

for df, col in [(ads, "date"), (orders, "order_date"), (sessions, "date")]:
    df["month"] = df[col].dt.to_period("M").dt.to_timestamp()
customers["month"] = customers["first_order_date"].dt.to_period("M").dt.to_timestamp()

# ---------- Reconciliation ----------
spend_total = ads["spend_egp"].sum()
revenue_total = orders["net_revenue_egp"].sum()
gp_total = orders["gross_profit_egp"].sum()
summary = {
    "spend_egp": round(spend_total, 2),
    "net_revenue_egp": round(revenue_total, 2),
    "gross_profit_egp": round(gp_total, 2),
    "profit_after_ads_egp": round(gp_total - spend_total, 2),
    "blended_roas": round(revenue_total / spend_total, 4),
    "orders": int(len(orders)),
    "customers": int(len(customers)),
    "blended_cac_egp": round(spend_total / len(customers), 2),
}
assert abs(spend_total - 61_620_965) < 5_000, spend_total
assert abs(revenue_total - 229_585_189) < 5_000, revenue_total

# ---------- Monthly KPIs ----------
monthly = (
    ads.groupby("month").agg(spend=("spend_egp", "sum"), impressions=("impressions", "sum"),
                             clicks=("clicks", "sum"))
    .join(sessions.groupby("month")["sessions"].sum())
    .join(orders.groupby("month").agg(revenue=("net_revenue_egp", "sum"),
                                      gross_profit=("gross_profit_egp", "sum"),
                                      orders=("order_id", "count")))
    .join(customers.groupby("month").size().rename("new_customers"))
    .reset_index()
)
monthly["roas"] = monthly["revenue"] / monthly["spend"]
monthly["cac"] = monthly["spend"] / monthly["new_customers"]
monthly["cpm"] = monthly["spend"] / monthly["impressions"] * 1000
monthly["ctr"] = monthly["clicks"] / monthly["impressions"]
monthly["cpc"] = monthly["spend"] / monthly["clicks"]
monthly["click_to_session"] = monthly["sessions"] / monthly["clicks"]
monthly["session_to_new"] = monthly["new_customers"] / monthly["sessions"]
monthly["aov"] = monthly["revenue"] / monthly["orders"]
monthly["profit_after_ads"] = monthly["gross_profit"] - monthly["spend"]
monthly.to_csv(os.path.join(OUT, "monthly_kpis.csv"), index=False)

# ---------- CAC decomposition (log decomposition, first 3 vs last 3 months) ----------
# Identity: CAC = CPM / (1000 * CTR * click_to_session * session_to_new)
first, last = monthly.iloc[:3], monthly.iloc[-3:]
def agg(df, num, den):
    return df[num].sum() / df[den].sum()
parts = {}
for name, df in [("first", first), ("last", last)]:
    parts[name] = {
        "cac": agg(df, "spend", "new_customers"),
        "cpm": agg(df, "spend", "impressions") * 1000,
        "ctr": agg(df, "clicks", "impressions"),
        "click_to_session": agg(df, "sessions", "clicks"),
        "session_to_new": agg(df, "new_customers", "sessions"),
        "aov": agg(df, "revenue", "orders"),
        "roas": agg(df, "revenue", "spend"),
    }
log_cac = math.log(parts["last"]["cac"] / parts["first"]["cac"])
decomp = []
for driver, sign in [("cpm", 1), ("ctr", -1), ("click_to_session", -1), ("session_to_new", -1)]:
    contrib = sign * math.log(parts["last"][driver] / parts["first"][driver])
    decomp.append({"driver": driver, "first_3m": parts["first"][driver],
                   "last_3m": parts["last"][driver],
                   "change_pct": (parts["last"][driver] / parts["first"][driver] - 1) * 100,
                   "log_contribution": contrib,
                   "share_of_cac_rise_pct": contrib / log_cac * 100 if log_cac else np.nan})
decomp_df = pd.DataFrame(decomp)
decomp_df.to_csv(os.path.join(OUT, "cac_decomposition.csv"), index=False)
summary["cac_first_3m"] = round(parts["first"]["cac"], 2)
summary["cac_last_3m"] = round(parts["last"]["cac"], 2)
summary["cac_change_pct"] = round((parts["last"]["cac"] / parts["first"]["cac"] - 1) * 100, 2)
summary["aov_first_3m"] = round(parts["first"]["aov"], 2)
summary["aov_last_3m"] = round(parts["last"]["aov"], 2)
summary["roas_first_3m"] = round(parts["first"]["roas"], 3)
summary["roas_last_3m"] = round(parts["last"]["roas"], 3)

# ---------- Channel economics ----------
ch_ads = ads.groupby("channel").agg(spend=("spend_egp", "sum"), impressions=("impressions", "sum"),
                                    clicks=("clicks", "sum"))
ch_ord = orders.groupby("channel").agg(orders=("order_id", "count"), revenue=("net_revenue_egp", "sum"),
                                       gross_profit=("gross_profit_egp", "sum"),
                                       return_rate=("returned", "mean"), delivery_rate=("delivered", "mean"))
ch_new = customers.groupby("acquisition_channel").size().rename("new_customers")
ch_new.index.name = "channel"
ch_sess = sessions.groupby("channel")["sessions"].sum()
channel = ch_ads.join(ch_ord).join(ch_new).join(ch_sess).reset_index()
channel["roas"] = channel["revenue"] / channel["spend"]
channel["cac"] = channel["spend"] / channel["new_customers"]
channel["cpc"] = channel["spend"] / channel["clicks"]
channel["ctr"] = channel["clicks"] / channel["impressions"]
channel["profit_after_ads"] = channel["gross_profit"] - channel["spend"]
channel["profit_per_spend"] = channel["profit_after_ads"] / channel["spend"]
channel["gp_per_customer"] = channel["gross_profit"] / channel["new_customers"]
channel["ltv_cac"] = channel["gp_per_customer"] / channel["cac"]
channel["aov"] = channel["revenue"] / channel["orders"]
channel = channel.sort_values("profit_after_ads", ascending=False)
channel.to_csv(os.path.join(OUT, "channel_economics.csv"), index=False)

# ---------- Category economics ----------
cat = orders.groupby("category").agg(orders=("order_id", "count"), revenue=("net_revenue_egp", "sum"),
                                     gross_profit=("gross_profit_egp", "sum"),
                                     return_rate=("returned", "mean"),
                                     avg_discount=("discount_pct", "mean")).reset_index()
cat["margin_pct"] = cat["gross_profit"] / cat["revenue"] * 100
cat["aov"] = cat["revenue"] / cat["orders"]
cat.to_csv(os.path.join(OUT, "category_economics.csv"), index=False)

# ---------- Cohort LTV & payback by acquisition channel ----------
ord_c = orders.merge(customers[["customer_id", "acquisition_channel", "month"]],
                     on="customer_id", suffixes=("", "_cohort"))
ord_c["month_offset"] = ((ord_c["order_date"].dt.year - ord_c["month_cohort"].dt.year) * 12
                         + ord_c["order_date"].dt.month - ord_c["month_cohort"].dt.month)
cohort_gp = (ord_c.groupby(["acquisition_channel", "month_offset"])["gross_profit_egp"].sum()
             .rename("gross_profit").reset_index())
cohort_n = customers.groupby("acquisition_channel").size().rename("customers")
cohort_gp["gp_per_customer"] = cohort_gp.apply(
    lambda r: r["gross_profit"] / cohort_n[r["acquisition_channel"]], axis=1)
cohort_gp = cohort_gp.sort_values(["acquisition_channel", "month_offset"])
cohort_gp["cum_gp_per_customer"] = cohort_gp.groupby("acquisition_channel")["gp_per_customer"].cumsum()
cohort_gp.to_csv(os.path.join(OUT, "cohort_ltv.csv"), index=False)

payback = {}
cac_by_ch = channel.set_index("channel")["cac"].to_dict()
for ch, g in cohort_gp.groupby("acquisition_channel"):
    hit = g[g["cum_gp_per_customer"] >= cac_by_ch[ch]]
    payback[ch] = int(hit["month_offset"].iloc[0]) if len(hit) else None
summary["payback_month_by_channel"] = payback

# Cohort retention heatmap (share of cohort with a net order in month +k), by cohort month
cohort_sizes = customers.groupby("month").size()
act = ord_c[ord_c["net_revenue_egp"] > 0].groupby(["month_cohort", "month_offset"])["customer_id"].nunique().reset_index()
act["retention"] = act.apply(lambda r: r["customer_id"] / cohort_sizes[r["month_cohort"]], axis=1)
heatmap = act.pivot(index="month_cohort", columns="month_offset", values="retention")
heatmap.to_csv(os.path.join(OUT, "cohort_retention_heatmap.csv"))

# ---------- Two-proportion test: COD delivery rate, TikTok vs Google ----------
def two_prop(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2
    p = (x1 + x2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se
    se_ci = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    try:
        from scipy.stats import norm
        pval = 2 * (1 - norm.cdf(abs(z)))
    except Exception:
        pval = math.erfc(abs(z) / math.sqrt(2))
    return p1, p2, z, pval, (p1 - p2 - 1.96 * se_ci, p1 - p2 + 1.96 * se_ci)

cod = orders[orders["payment_method"] == "COD"]
tt, gg = cod[cod["channel"] == "TikTok"], cod[cod["channel"] == "Google"]
p1, p2, z, pval, ci = two_prop(tt["delivered"].sum(), len(tt), gg["delivered"].sum(), len(gg))
summary["cod_delivery_test"] = {
    "tiktok_rate": round(float(p1), 4), "tiktok_n": int(len(tt)),
    "google_rate": round(float(p2), 4), "google_n": int(len(gg)),
    "diff_pp": round(float((p1 - p2) * 100), 2), "z": round(float(z), 2),
    "p_value": float(pval), "ci95_diff": [round(float(ci[0]), 4), round(float(ci[1]), 4)],
}

# Meta Prospecting creative fatigue: CTR first vs last quarter
meta_p = ads[ads["campaign_id"] == 1].copy()
meta_p["q"] = np.where(meta_p["date"] < "2025-10-01", "first_q",
                       np.where(meta_p["date"] >= "2026-10-01", "last_q", "mid"))
fq = meta_p.groupby("q").apply(lambda d: d["clicks"].sum() / d["impressions"].sum())
summary["meta_prospecting_ctr"] = {k: round(float(v), 5) for k, v in fq.items()}

# ---------- Budget reallocation scenarios (constant-returns assumption, labelled) ----------
# Shift X% of Meta spend (only loss-making channel) to Influencers+TikTok,
# expected profit change = shifted * (dest profit/spend - source profit/spend).
pps = channel.set_index("channel")["profit_per_spend"].to_dict()
sp = channel.set_index("channel")["spend"].to_dict()
src_spend = sp["Meta"]
src_pps = pps["Meta"]
dst_spend = sp["Influencers"] + sp["TikTok"]
dst_pps = (pps["Influencers"] * sp["Influencers"] + pps["TikTok"] * sp["TikTok"]) / dst_spend
scenarios = []
for pct in (0.10, 0.20, 0.30):
    shifted = src_spend * pct
    scenarios.append({"shift_pct_of_meta_spend": pct * 100, "shifted_egp": round(shifted),
                      "expected_profit_change_egp": round(shifted * (dst_pps - src_pps)),
                      "assumption": "constant profit-per-spend at observed channel averages"})
pd.DataFrame(scenarios).to_csv(os.path.join(OUT, "budget_scenarios.csv"), index=False)
summary["budget_scenarios"] = scenarios
summary["profit_per_spend"] = {k: round(float(v), 4) for k, v in pps.items()}

# Discount / payment cuts
disc = orders.groupby("discount_pct").agg(orders=("order_id", "count"),
                                          revenue=("net_revenue_egp", "sum"),
                                          gross_profit=("gross_profit_egp", "sum"),
                                          return_rate=("returned", "mean")).reset_index()
disc["margin_pct"] = disc["gross_profit"] / disc["revenue"] * 100
disc.to_csv(os.path.join(OUT, "discount_cuts.csv"), index=False)
pay = orders.groupby("payment_method").agg(orders=("order_id", "count"),
                                           delivery_rate=("delivered", "mean"),
                                           revenue=("net_revenue_egp", "sum")).reset_index()
pay.to_csv(os.path.join(OUT, "payment_cuts.csv"), index=False)


# Cross aggregates so dashboard period/channel/category filters recompute honestly
mc_ads = ads.groupby(["month", "channel"]).agg(spend=("spend_egp", "sum"), impressions=("impressions", "sum"), clicks=("clicks", "sum")).reset_index()
mc_ord = orders.groupby(["month", "channel"]).agg(revenue=("net_revenue_egp", "sum"), gross_profit=("gross_profit_egp", "sum"), orders=("order_id", "count")).reset_index()
mc_new = customers.groupby(["month", "acquisition_channel"]).size().rename("new_customers").reset_index().rename(columns={"acquisition_channel": "channel"})
monthly_channel = mc_ads.merge(mc_ord, on=["month", "channel"], how="outer").merge(mc_new, on=["month", "channel"], how="outer").fillna(0)
monthly_channel.to_csv(os.path.join(OUT, "monthly_channel.csv"), index=False)
monthly_category = orders.groupby(["month", "category"]).agg(revenue=("net_revenue_egp", "sum"), gross_profit=("gross_profit_egp", "sum"), orders=("order_id", "count"), return_rate=("returned", "mean")).reset_index()
monthly_category.to_csv(os.path.join(OUT, "monthly_category.csv"), index=False)

# ---------- Dashboard aggregates ----------
def records(df):
    out = df.copy()
    for c in out.columns:
        if str(out[c].dtype).startswith("datetime"):
            out[c] = out[c].dt.strftime("%Y-%m")
    return out.round(4).to_dict("records")

agg = {
    "summary": summary,
    "monthly": records(monthly),
    "channel": records(channel),
    "category": records(cat),
    "cac_decomposition": records(decomp_df),
    "cohort_heatmap": {
        "cohorts": [d.strftime("%Y-%m") for d in heatmap.index],
        "offsets": [int(c) for c in heatmap.columns],
        "values": [[None if pd.isna(v) else round(float(v), 4) for v in row]
                   for row in heatmap.values],
    },
    "monthly_channel": records(monthly_channel),
    "monthly_category": records(monthly_category),
    "discount": records(disc),
    "payment": records(pay),
}
with open(os.path.join(OUT, "dashboard_aggregates.json"), "w") as f:
    json.dump(agg, f, indent=1)

with open(os.path.join(OUT, "summary.md"), "w") as f:
    f.write("# Analysis summary (synthetic data)\n\n```json\n")
    f.write(json.dumps(summary, indent=1))
    f.write("\n```\n")

print(json.dumps(summary, indent=1))
print("\nChannel economics:\n", channel.round(3).to_string(index=False))
print("\nCAC decomposition:\n", decomp_df.round(3).to_string(index=False))
