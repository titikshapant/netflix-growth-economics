import plotly.graph_objects as go
from plotly.subplots import make_subplots

NAVY, STEEL, TEAL, GOLD, SLATE = "#1B2A4A", "#2C5F8A", "#4A9B8E", "#C9954C", "#6B7FA3"


def style(fig, title, h=480):
    fig.update_layout(template="simple_white", height=h, font=dict(color=NAVY),
                      title=dict(text=f"<b>{title}</b>", x=0.02),
                      legend=dict(orientation="h", y=-0.2, x=0.5, xanchor="center"))
    return fig


def fig_margin(a):
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_bar(x=a.year, y=a.revenue_usd_b, name="Revenue ($B)", marker_color=STEEL)
    fig.add_bar(x=a.year, y=a.content_cost, name="Content cost ($B)", marker_color=GOLD)
    fig.add_scatter(x=a.year, y=a.efficiency_x, name="Efficiency (x)", mode="lines+markers+text",
                    text=a.efficiency_x.round(2).astype(str) + "x", textposition="top center",
                    line=dict(color=NAVY, width=3), secondary_y=True)
    fig.update_yaxes(range=[1.5, 2.8], showgrid=False, secondary_y=True)
    fig.update_xaxes(dtick=1)
    return style(fig, "Revenue outgrew content cost: efficiency 2.10x to 2.38x")


def fig_leverage(a):
    fig = go.Figure()
    fig.add_scatter(x=a.year, y=a.content_pct_rev, name="Content % of revenue", mode="lines+markers",
                    line=dict(color=GOLD, width=3))
    fig.add_scatter(x=a.year, y=a.op_margin_pct, name="Operating margin %", mode="lines+markers",
                    line=dict(color=STEEL, width=3))
    fig.update_xaxes(dtick=1)
    return style(fig, "Operating margin doubled as content cost shrank relative to revenue")


def fig_net_adds(q):
    colors = [SLATE if s.endswith("'22") else STEEL for s in q.quarter]
    fig = go.Figure(go.Bar(x=q.quarter, y=q.net_adds_m, marker_color=colors,
                           text=q.net_adds_m.map(lambda v: f"{v:+.1f}M"), textposition="outside"))
    fig.add_vrect(x0=4.5, x1=6.5, fillcolor=GOLD, opacity=0.18, line_width=0,
                  annotation_text="Paid-sharing rollout (May 2023)", annotation_position="top left")
    fig.update_yaxes(range=[-3, 16])
    return style(fig, "Paid sharing re-accelerated growth: 29.5M net adds in 2023 vs 8.9M in 2022")


def fig_churn(sens):
    fig = go.Figure(go.Bar(x=sens.bps.astype(str) + " bps", y=sens.cancellations_avoided_m,
                           marker_color=TEAL, text=sens.cancellations_avoided_m, textposition="outside"))
    return style(fig, "ILLUSTRATIVE SCENARIO: cancellations avoided per month (Netflix does not publish churn)")


def fig_region_gap(r):
    fig = go.Figure()
    fig.add_bar(x=r.region, y=r.member_share_pct, name="Share of members", marker_color=SLATE)
    fig.add_bar(x=r.region, y=r.revenue_share_pct, name="Share of revenue", marker_color=STEEL)
    return style(fig, "APAC: 17% of members but only 11% of revenue")


def fig_bubble(r):
    fig = go.Figure(go.Scatter(x=r.arm_usd, y=r.yoy_growth_pct, mode="markers+text", text=r.region,
                               textposition="top center",
                               marker=dict(size=r.paid_memberships_m * 0.9, color=[STEEL, SLATE, GOLD, TEAL],
                                           opacity=0.85)))
    fig.update_xaxes(title_text="Average revenue per membership ($/month)")
    fig.update_yaxes(title_text="YoY member growth (%)")
    return style(fig, "Fastest growth sits where monetisation is lowest")


def fig_originals(a):
    fig = go.Figure()
    fig.add_bar(x=a.year, y=a.licensed_amort_usd_b, name="Licensed ($B)", marker_color=SLATE)
    fig.add_bar(x=a.year, y=a.produced_amort_usd_b, name="Produced ($B)", marker_color=STEEL)
    fig.update_layout(barmode="stack")
    return style(fig, "Pivot to originals: produced content went from 14% to 50% of content cost")