import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="Analysis", page_icon="📊", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }
.stApp { background: linear-gradient(135deg, #0a0d14 0%, #0d1220 50%, #0a0d14 100%); }

.page-title { font-size: 24px; font-weight: 700; color: #f1f5f9; margin-bottom: 4px; }
.page-sub   { font-size: 13px; color: #6b7280; margin-bottom: 24px; }

.section-header {
    font-size: 12px; font-weight: 600; color: #6b7280;
    text-transform: uppercase; letter-spacing: 0.1em;
    margin: 28px 0 14px;
    display: flex; align-items: center; gap: 8px;
}
.section-header::after { content: ''; flex: 1; height: 1px; background: #1e293b; }

.pred-card {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 20px;
    text-align: center;
}
.pred-label { font-size: 11px; color: #6b7280; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 8px; }
.pred-value { font-family: 'JetBrains Mono', monospace; font-size: 22px; font-weight: 600; }

.sub-card {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.sub-name   { font-size: 15px; font-weight: 600; color: #e2e8f0; }
.sub-detail { font-size: 12px; color: #6b7280; margin-top: 2px; }
.sub-amount { font-family: 'JetBrains Mono', monospace; font-size: 16px; font-weight: 600; color: #a78bfa; }
.sub-badge  { display:inline-block; font-size:10px; background:rgba(167,139,250,0.15); color:#a78bfa; padding:2px 8px; border-radius:20px; font-weight:600; margin-top:4px; }

.fraud-row {
    background: linear-gradient(135deg, rgba(239,68,68,0.08), rgba(220,38,38,0.04));
    border: 1px solid rgba(239,68,68,0.25);
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.fraud-name   { font-size: 14px; font-weight: 500; color: #fca5a5; }
.fraud-reason { font-size: 11px; color: #f87171; margin-top: 2px; }
.fraud-amount { font-family: 'JetBrains Mono', monospace; font-size: 15px; font-weight: 600; color: #f87171; }

.insight-card {
    background: rgba(59,130,246,0.08);
    border: 1px solid rgba(59,130,246,0.2);
    border-left: 3px solid #3b82f6;
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 10px;
    font-size: 13px;
    color: #bfdbfe;
    line-height: 1.5;
}

#MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─── Mock Data ───────────────────────────────────────────────────────────────
random.seed(99)
days = 90
base_date = datetime.today()
dates_90 = [(base_date - timedelta(days=i)).strftime("%b %d") for i in range(days - 1, -1, -1)]
daily_spend = [random.randint(400, 4000) for _ in dates_90]

# Last 30 days for trend
dates_30 = dates_90[-30:]
spend_30  = daily_spend[-30:]

# ─── Page Title ──────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">📊 Spending Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="page-sub">Insights, predictions, subscriptions & fraud detection</div>', unsafe_allow_html=True)

# ─── Prediction Cards ────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🔮 Month-end predictions</div>', unsafe_allow_html=True)

p1, p2, p3, p4 = st.columns(4)
with p1:
    st.markdown('<div class="pred-card"><div class="pred-label">Projected Spend</div><div class="pred-value" style="color:#fbbf24">₹34,100</div></div>', unsafe_allow_html=True)
with p2:
    st.markdown('<div class="pred-card"><div class="pred-label">Days Left</div><div class="pred-value" style="color:#60a5fa">17</div></div>', unsafe_allow_html=True)
with p3:
    st.markdown('<div class="pred-card"><div class="pred-label">Budget Remaining</div><div class="pred-value" style="color:#34d399">₹5,900</div></div>', unsafe_allow_html=True)
with p4:
    st.markdown('<div class="pred-card"><div class="pred-label">Daily Limit Left</div><div class="pred-value" style="color:#a78bfa">₹347</div></div>', unsafe_allow_html=True)

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

# ─── Charts Row ──────────────────────────────────────────────────────────────
col_pie, col_line = st.columns([1, 2], gap="large")

with col_pie:
    st.markdown('<div class="section-header">🍩 Category breakdown</div>', unsafe_allow_html=True)

    cats   = ["Food", "Bills", "Transport", "Entertainment", "Other"]
    values = [8420, 7800, 3200, 2100, 6250]
    colors = ["#fbbf24", "#34d399", "#60a5fa", "#a78bfa", "#9ca3af"]

    fig_pie = go.Figure(go.Pie(
        labels=cats, values=values, hole=0.6,
        marker=dict(colors=colors, line=dict(color="#0a0d14", width=3)),
        textinfo="none",
        hovertemplate="<b>%{label}</b><br>₹%{value:,} (%{percent})<extra></extra>",
    ))
    fig_pie.add_annotation(text="<b>₹27,770</b>", x=0.5, y=0.55,
        font=dict(size=15, color="#f1f5f9", family="JetBrains Mono"), showarrow=False)
    fig_pie.add_annotation(text="total", x=0.5, y=0.40,
        font=dict(size=11, color="#6b7280"), showarrow=False)
    fig_pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=0, b=0), height=260,
        legend=dict(orientation="v", font=dict(size=11, color="#94a3b8"), bgcolor="rgba(0,0,0,0)", x=1.0),
    )
    st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})

with col_line:
    st.markdown('<div class="section-header">📈 Daily spending trend — last 30 days</div>', unsafe_allow_html=True)

    avg_spend = sum(spend_30) / len(spend_30)
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(
        x=dates_30, y=spend_30,
        mode="lines", name="Daily spend",
        line=dict(color="#3b82f6", width=2, shape="spline"),
        fill="tozeroy", fillcolor="rgba(59,130,246,0.07)",
    ))
    fig_line.add_hline(y=avg_spend, line_dash="dot", line_color="rgba(251,191,36,0.5)",
        annotation_text=f"Avg ₹{avg_spend:.0f}", annotation_position="right",
        annotation_font_color="#fbbf24", annotation_font_size=11)
    fig_line.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=60, t=10, b=0), height=260,
        showlegend=False,
        xaxis=dict(tickfont=dict(size=9, color="#4b5563"), gridcolor="rgba(255,255,255,0.03)", tickangle=-40, nticks=10),
        yaxis=dict(tickfont=dict(size=10, color="#4b5563"), gridcolor="rgba(255,255,255,0.04)", tickformat="₹,.0f"),
        hovermode="x unified",
    )
    st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

# ─── Bar Chart: Category vs Budget ───────────────────────────────────────────
st.markdown('<div class="section-header">📊 Spend vs. budget by category</div>', unsafe_allow_html=True)

budgets = [10000, 8000, 4000, 3000, 8000]
fig_bar = go.Figure()
fig_bar.add_trace(go.Bar(name="Budget", x=cats, y=budgets,
    marker_color="rgba(255,255,255,0.08)", marker_line=dict(color="rgba(255,255,255,0.15)", width=1)))
fig_bar.add_trace(go.Bar(name="Spent",  x=cats, y=values,
    marker_color=["#fbbf24" if v <= b else "#ef4444" for v, b in zip(values, budgets)]))
fig_bar.update_layout(
    barmode="overlay",
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    height=220, margin=dict(l=0, r=0, t=10, b=0),
    xaxis=dict(tickfont=dict(size=11, color="#6b7280"), gridcolor="rgba(0,0,0,0)"),
    yaxis=dict(tickfont=dict(size=11, color="#6b7280"), gridcolor="rgba(255,255,255,0.04)", tickformat="₹,.0f"),
    legend=dict(font=dict(size=11, color="#94a3b8"), bgcolor="rgba(0,0,0,0)"),
    bargap=0.3,
)
st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})

# ─── Subscriptions + Fraud (side by side) ────────────────────────────────────
col_sub, col_fraud = st.columns([1, 1], gap="large")

with col_sub:
    st.markdown('<div class="section-header">🔁 Detected subscriptions</div>', unsafe_allow_html=True)

    subs = [
        {"name": "Netflix",       "amount": 649, "frequency": "Monthly", "last": "Dec 14", "next": "Jan 14"},
        {"name": "Spotify",       "amount": 119, "frequency": "Monthly", "last": "Dec 9",  "next": "Jan 9"},
        {"name": "Amazon Prime",  "amount": 299, "frequency": "Monthly", "last": "Dec 2",  "next": "Jan 2"},
        {"name": "Gym Membership","amount": 999, "frequency": "Monthly", "last": "Dec 1",  "next": "Jan 1"},
    ]

    total_sub = sum(s["amount"] for s in subs)
    st.markdown(f'<div style="font-size:12px; color:#6b7280; margin-bottom:12px;">Auto-detected from recurring payment patterns · <b style="color:#a78bfa">₹{total_sub:,}/month</b></div>', unsafe_allow_html=True)

    for s in subs:
        st.markdown(f"""
        <div class="sub-card">
            <div>
                <div class="sub-name">{s["name"]}</div>
                <div class="sub-detail">Last: {s["last"]} · Next: {s["next"]}</div>
                <span class="sub-badge">{s["frequency"]}</span>
            </div>
            <div class="sub-amount">₹{s["amount"]}</div>
        </div>
        """, unsafe_allow_html=True)

with col_fraud:
    st.markdown('<div class="section-header">🚨 Fraud detections</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size:12px; color:#6b7280; margin-bottom:12px;">Transactions flagged as >3× your daily average</div>', unsafe_allow_html=True)

    frauds = [
        {"merchant": "Unknown Merchant",       "amount": 12000, "date": "Dec 10", "ratio": "3.8×"},
        {"merchant": "International Transfer", "amount": 15000, "date": "Dec 7",  "ratio": "4.1×"},
    ]

    for f in frauds:
        st.markdown(f"""
        <div class="fraud-row">
            <div>
                <div class="fraud-name">⚡ {f["merchant"]}</div>
                <div class="fraud-reason">{f["ratio"]} above average · {f["date"]}</div>
            </div>
            <div class="fraud-amount">₹{f["amount"]:,}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    # ── AI Insights ──
    st.markdown('<div class="section-header">💡 AI insights</div>', unsafe_allow_html=True)

    insights = [
        "You spend <b>₹2,200 more on food</b> on weekends than weekdays. Meal prepping could save ~₹3,800/month.",
        "Your <b>Electricity bill dropped 18%</b> this month compared to October. Keep it up!",
        "You have <b>4 active subscriptions</b> totalling ₹2,066/month. Netflix + Prime overlap — consider cancelling one.",
    ]

    for insight in insights:
        st.markdown(f'<div class="insight-card">💬 {insight}</div>', unsafe_allow_html=True)
