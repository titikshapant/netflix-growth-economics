from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"


def load():
    annual = pd.read_csv(DATA / "annual_financials.csv")
    quarterly = pd.read_csv(DATA / "quarterly_memberships.csv")
    regional = pd.read_csv(DATA / "regional_q4_2023.csv")
    regional_ye = pd.read_csv(DATA / "regional_year_end_memberships.csv")
    return annual, quarterly, regional, regional_ye


def annual_metrics(annual):
    df = annual.copy()
    df["content_cost"] = df.licensed_amort_usd_b + df.produced_amort_usd_b
    df["efficiency_x"] = df.revenue_usd_b / df.content_cost
    df["content_pct_rev"] = df.content_cost / df.revenue_usd_b * 100
    df["op_margin_pct"] = df.operating_income_usd_b / df.revenue_usd_b * 100
    df["produced_share_pct"] = df.produced_amort_usd_b / df.content_cost * 100
    avg_members = (df.paid_memberships_ye_m + df.paid_memberships_ye_m.shift()) / 2
    df["arm_usd"] = df.revenue_usd_b * 1000 / avg_members / 12
    return df.round(3)


def quarterly_metrics(q):
    df = q.copy()
    df["net_adds_m"] = df.paid_memberships_m.diff().round(2)
    return df.iloc[1:].reset_index(drop=True)


def churn_scenario(subs_m, arm, baseline_pct, new_pct):
    delta = baseline_pct - new_pct
    saved_m = subs_m * delta / 100
    return {"bps": int(round(delta * 100)),
            "cancellations_avoided_m": round(saved_m, 2),
            "revenue_protected_usd_m": round(saved_m * arm, 1)}


def churn_sensitivity(subs_m, arm, baseline=2.1, deltas=(0.2, 0.4, 0.6, 0.8, 1.0)):
    return pd.DataFrame([churn_scenario(subs_m, arm, baseline, baseline - d) for d in deltas])


def regional_table(regional, regional_ye):
    df = regional.copy()
    df["member_share_pct"] = df.paid_memberships_m / df.paid_memberships_m.sum() * 100
    df["revenue_share_pct"] = df.revenue_usd_b / df.revenue_usd_b.sum() * 100
    prev = regional_ye[regional_ye.year == 2022].set_index("region").paid_memberships_m
    df["yoy_growth_pct"] = (df.set_index("region").paid_memberships_m / prev - 1).values * 100
    df["arm_vs_ucan_x"] = df.arm_usd / df.loc[df.region == "UCAN", "arm_usd"].iloc[0]
    return df.round(2)