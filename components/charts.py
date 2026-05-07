"""
Reusable chart functions used across multiple Streamlit pages.
All functions return a Plotly figure object — call st.plotly_chart(fig) to render.
"""

import plotly.express as px
import plotly.graph_objects as go
from typing import List, Dict


# ── Color Palette ─────────────────────────────────────────────────────────────

CATEGORY_COLORS = {
    "food":          "#3B82F6",   # blue
    "transport":     "#10B981",   # green
    "entertainment": "#8B5CF6",   # purple
    "bills":         "#F59E0B",   # amber
    "other":         "#6B7280",   # gray
}

STATUS_COLORS = {
    "ok":      "#16A34A",
    "warning": "#D97706",
    "over":    "#DC2626",
}


# ── Pie Chart — Category Breakdown ───────────────────────────────────────────

def category_pie_chart(breakdown: Dict[str, float], title: str = "Spending by Category"):
    """
    Donut pie chart showing spend per category.

    Input: { "food": 3200, "transport": 1500, ... }
    """
    categories = [k for k, v in breakdown.items() if v > 0]
    amounts    = [breakdown[k] for k in categories]
    colors     = [CATEGORY_COLORS.get(c, "#9CA3AF") for c in categories]

    fig = px.pie(
        values=amounts,
        names=categories,
        title=title,
        hole=0.45,
        color_discrete_sequence=colors,
    )
    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}<br>%{percent}<extra></extra>"
    )
    fig.update_layout(
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.3),
        margin=dict(t=40, b=40, l=10, r=10),
        height=380,
    )
    return fig


# ── Line Chart — Daily Spending Trend ────────────────────────────────────────

def daily_trend_chart(daily_data: List[Dict], title: str = "Daily Spending Trend"):
    """
    Line chart showing spending over time.

    Input: [ { "date": "2025-01-01", "amount": 850 }, ... ]
    """
    if not daily_data:
        return go.Figure().update_layout(title="No data available")

    dates   = [d["date"] for d in daily_data]
    amounts = [d["amount"] for d in daily_data]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=amounts,
        mode="lines+markers",
        name="Daily Spend",
        line=dict(color="#3B82F6", width=2.5),
        marker=dict(size=5, color="#1D4ED8"),
        hovertemplate="<b>%{x}</b><br>₹%{y:,.0f}<extra></extra>",
        fill="tozeroy",
        fillcolor="rgba(59,130,246,0.08)"
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title="Amount (₹)",
        height=320,
        margin=dict(t=40, b=40, l=10, r=10),
        hovermode="x unified",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(tickprefix="₹", tickformat=","),
    )
    return fig


# ── Bar Chart — Spend vs Budget ───────────────────────────────────────────────

def budget_comparison_chart(comparison: List[Dict], title: str = "Spending vs Budget"):
    """
    Grouped bar chart comparing actual spend vs budget limit per category.

    Input: output of get_budget_comparison()
    [
        { "category": "food", "spent": 3200, "limit": 3000, "status": "over" },
        ...
    ]
    """
    categories = [c["category"].title() for c in comparison]
    spent      = [c["spent"]  for c in comparison]
    limits     = [c["limit"]  for c in comparison]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Spent",
        x=categories,
        y=spent,
        marker_color=[STATUS_COLORS.get(c["status"], "#6B7280") for c in comparison],
        hovertemplate="<b>%{x}</b><br>Spent: ₹%{y:,.0f}<extra></extra>",
    ))
    fig.add_trace(go.Bar(
        name="Budget Limit",
        x=categories,
        y=limits,
        marker_color="rgba(209,213,219,0.6)",
        hovertemplate="<b>%{x}</b><br>Limit: ₹%{y:,.0f}<extra></extra>",
    ))

    fig.update_layout(
        title=title,
        barmode="group",
        height=340,
        margin=dict(t=40, b=40, l=10, r=10),
        yaxis=dict(tickprefix="₹", tickformat=","),
        legend=dict(orientation="h", yanchor="bottom", y=-0.35),
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


# ── Horizontal Bar — Top Merchants ────────────────────────────────────────────

def top_merchants_chart(transactions: List[Dict], top_n: int = 8, title: str = "Top Merchants"):
    """
    Horizontal bar chart of top spending merchants.

    Input: list of transaction dicts
    """
    from collections import defaultdict
    merchant_spend = defaultdict(float)
    for txn in transactions:
        merchant_spend[txn.get("merchant", "Unknown")] += txn.get("amount", 0)

    sorted_merchants = sorted(merchant_spend.items(), key=lambda x: x[1], reverse=True)[:top_n]

    if not sorted_merchants:
        return go.Figure().update_layout(title="No data")

    names   = [m[0] for m in reversed(sorted_merchants)]
    amounts = [m[1] for m in reversed(sorted_merchants)]

    fig = go.Figure(go.Bar(
        x=amounts,
        y=names,
        orientation="h",
        marker_color="#3B82F6",
        hovertemplate="<b>%{y}</b><br>₹%{x:,.0f}<extra></extra>",
    ))
    fig.update_layout(
        title=title,
        height=max(250, top_n * 40),
        margin=dict(t=40, b=20, l=10, r=10),
        xaxis=dict(tickprefix="₹", tickformat=","),
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


# ── Goal Progress Chart ───────────────────────────────────────────────────────

def goal_progress_chart(goals: List[Dict], title: str = "Goal Progress"):
    """
    Horizontal progress bars for each goal.

    Input: list of goal dicts with target_amount and saved_amount
    """
    if not goals:
        return go.Figure().update_layout(title="No goals set")

    names    = [g.get("title", "Goal") for g in goals]
    percents = [
        min((g.get("saved_amount", 0) / max(g.get("target_amount", 1), 1)) * 100, 100)
        for g in goals
    ]
    colors   = ["#16A34A" if p >= 100 else "#3B82F6" for p in percents]

    fig = go.Figure(go.Bar(
        x=percents,
        y=names,
        orientation="h",
        marker_color=colors,
        hovertemplate="<b>%{y}</b><br>%{x:.1f}% complete<extra></extra>",
        text=[f"{p:.0f}%" for p in percents],
        textposition="inside",
    ))
    fig.update_layout(
        title=title,
        xaxis=dict(range=[0, 100], ticksuffix="%"),
        height=max(200, len(goals) * 60),
        margin=dict(t=40, b=20, l=10, r=10),
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig
