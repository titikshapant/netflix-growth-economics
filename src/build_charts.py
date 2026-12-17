from pathlib import Path
from . import metrics as m, charts as c

OUT = Path(__file__).resolve().parent.parent / "charts"

annual, quarterly, regional, regional_ye = m.load()
a, q = m.annual_metrics(annual), m.quarterly_metrics(quarterly)
r = m.regional_table(regional, regional_ye)
sens = m.churn_sensitivity(a.paid_memberships_ye_m.iloc[-1], a.arm_usd.iloc[-1])

figs = {"1_margin": c.fig_margin(a), "2_leverage": c.fig_leverage(a), "3_net_adds": c.fig_net_adds(q),
        "4_churn_scenario": c.fig_churn(sens), "5_region_gap": c.fig_region_gap(r),
        "6_region_bubble": c.fig_bubble(r), "7_originals": c.fig_originals(a)}
for name, fig in figs.items():
    fig.write_html(OUT / f"{name}.html", include_plotlyjs="cdn")
print("built", len(figs), "charts")