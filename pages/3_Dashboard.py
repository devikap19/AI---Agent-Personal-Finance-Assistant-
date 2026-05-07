import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.main { background: #0a0d14; }

.stApp {
    background: linear-gradient(135deg, #0a0d14 0%, #0d1220 50%, #0a0d14 100%);
}

/* Metric Cards */
.metric-card {
    background: linear-gradient(145deg, #111827, #1a2235);
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 24px;
    position: relative;
    overflow: hidden;
}

.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
}

.metric-card.green::before { background: linear-gradient(90deg, #10b981, #059669); }
.metric-card.blue::before  { background: linear-gradient(90deg, #3b82f6, #2563eb); }
.metric-card.amber::before { background: linear-gradient(90deg, #f59e0b, #d97706); }
.metric-card.red::before   { background: linear-gradient(90deg, #ef4444, #dc2626); }

.metric-label {
    font-size: 12px;
    font-weight: 500;
    color: #6b7280;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 8px;
}

.metric-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 28px;
    font-weight: 600;
    color: #f1f5f9;
    line-height: 1;
    margin-bottom: 4px;
}

.metric-sub {
    font-size: 12px;
    color: #6b7280;
}

/* Fraud Alert */
.fraud-alert {
    background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(220,38,38,0.08));
    border: 1px solid rgba(239,68,68,0.4);
    border-left: 4px solid #ef4444;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 12px;
}

.fraud-alert-title {
    font-size: 13px;
    font-weight: 600;
    color: #fca5a5;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.fraud-alert-body {
    font-size: 13px;
    color: #f87171;
}

/* Section Headers */
.section-header {
    font-size: 13px;
    font-weight: 600;
    color: #6b7280;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 0 0 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.section-header::after {
    content: '';
    flex: 1;
    height: 1px;
    background: #1e293b;
}

/* Transaction Row */
.txn-row {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    transition: border-color 0.2s;
}

.txn-row:hover { border-color: #374151; }

.txn-name { font-size: 14px; font-weight: 500; color: #e2e8f0; }
.txn-cat  { font-size: 11px; color: #6b7280; margin-top: 2px; }
.txn-date { font-size: 11px; color: #4b5563; text-align: right; }

.txn-amount-debit  { font-family: 'JetBrains Mono', monospace; font-size: 15px; font-weight: 600; color: #f87171; }
.txn-amount-credit { font-family: 'JetBrains Mono', monospace; font-size: 15px; font-weight: 600; color: #34d399; }

/* Category Badge */
.cat-badge {
    display: inline-block;
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 2px 8px;
    border-radius: 20px;
}
.cat-food          { background: rgba(251,191,36,0.15); color: #fbbf24; }
.cat-transport     { background: rgba(59,130,246,0.15); color: #60a5fa; }
.cat-entertainment { background: rgba(167,139,250,0.15); color: #a78bfa; }
.cat-bills         { background: rgba(52,211,153,0.15); color: #34d399; }
.cat-other         { background: rgba(156,163,175,0.15); color: #9ca3af; }

/* Welcome Banner */
.welcome-banner {
    background: linear-gradient(135deg, #1e3a5f 0%, #1a2d4a 50%, #0f2035 100%);
    border: 1px solid #1e3d6b;
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 8px;
}

.welcome-title { font-size: 22px; font-weight: 700; color: #f1f5f9; margin-bottom: 4px; }
.welcome-sub   { font-size: 14px; color: #94a3b8; }

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

div[data-testid="stVerticalBlock"] > div { gap: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ─── Mock Data ───────────────────────────────────────────────────────────────
if "user" not in st.session_state:
    st.session_state.user = {"name": "Alex Kumar", "email": "demo@finance.com"}

MOCK_TRANSACTIONS = [
    {"name": "Zomato",        "category": "food",          "amount": -450,    "date": "Today, 2:14 PM",    "type": "debit"},
    {"name": "Salary Credit", "category": "other",         "amount": 75000,   "date": "Yesterday",         "type": "credit"},
    {"name": "Netflix",       "category": "entertainment", "amount": -649,    "date": "Dec 14",            "type": "debit"},
    {"name": "Uber",          "category": "transport",     "amount": -280,    "date": "Dec 13",            "type": "debit"},
    {"name": "Electricity",   "category": "bills",         "amount": -2200,   "date": "Dec 12",            "type": "debit"},
    {"name": "Swiggy",        "category": "food",          "amount": -380,    "date": "Dec 12",            "type": "debit"},
    {"name": "SUSPICIOUS TXN","category": "other",         "amount": -12000,  "date": "Dec 10",            "type": "debit", "fraud": True},
    {"name": "Spotify",       "category": "entertainment", "amount": -119,    "date": "Dec 9",             "type": "debit"},
]

FRAUD_ALERTS = [
    {"merchant": "Unknown Merchant", "amount": 12000, "date": "Dec 10", "reason": "3.8× above your average spend"},
    {"merchant": "International Transfer", "amount": 15000, "date": "Dec 7",  "reason": "4.1× above your average spend"},
]

# ─── Header ──────────────────────────────────────────────────────────────────
user_name = st.session_state.get("user", {}).get("name", "Alex Kumar")
col_title, col_actions = st.columns([3, 1])
with col_title:
    st.markdown(f"""
    <div class="welcome-banner">
        <div class="welcome-title">Good evening, {user_name.split()[0]} 👋</div>
        <div class="welcome-sub">Here's your financial snapshot for December 2024</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

# ─── Metric Cards ────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="metric-card green">
        <div class="metric-label">💰 Current Balance</div>
        <div class="metric-value">₹47,230</div>
        <div class="metric-sub">↑ ₹12,800 from last month</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="metric-card blue">
        <div class="metric-label">📤 Monthly Spend</div>
        <div class="metric-value">₹27,770</div>
        <div class="metric-sub">of ₹40,000 budget used</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="metric-card amber">
        <div class="metric-label">🔮 Month-End Forecast</div>
        <div class="metric-value">₹34,100</div>
        <div class="metric-sub">projected total spend</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="metric-card red">
        <div class="metric-label">⚠️ Fraud Alerts</div>
        <div class="metric-value">2</div>
        <div class="metric-sub">flagged transactions this month</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)

# ─── Main Layout ─────────────────────────────────────────────────────────────
col_left, col_right = st.columns([3, 2], gap="large")

with col_left:
    # ── Mini Spend Trend Chart ──
    st.markdown('<div class="section-header">📈 Spending trend — last 14 days</div>', unsafe_allow_html=True)

    dates = [(datetime.today() - timedelta(days=i)).strftime("%b %d") for i in range(13, -1, -1)]
    amounts = [random.randint(800, 4500) for _ in dates]
    avg = sum(amounts) / len(amounts)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates, y=amounts,
        mode="lines+markers",
        line=dict(color="#3b82f6", width=2.5, shape="spline"),
        marker=dict(size=5, color="#3b82f6", line=dict(width=0)),
        fill="tozeroy",
        fillcolor="rgba(59,130,246,0.08)",
        name="Daily spend"
    ))
    fig.add_hline(
        y=avg, line_dash="dot", line_color="rgba(251,191,36,0.6)",
        annotation_text=f"Avg ₹{avg:.0f}", annotation_position="right",
        annotation_font_color="#fbbf24", annotation_font_size=11
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=60, t=10, b=0),
        height=180,
        showlegend=False,
        xaxis=dict(
            tickfont=dict(size=10, color="#4b5563"),
            gridcolor="rgba(255,255,255,0.03)",
            tickangle=-30,
        ),
        yaxis=dict(
            tickfont=dict(size=10, color="#4b5563"),
            gridcolor="rgba(255,255,255,0.04)",
            tickformat="₹,.0f",
        ),
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # ── Recent Transactions ──
    st.markdown('<div class="section-header">🧾 Recent transactions</div>', unsafe_allow_html=True)

    for txn in MOCK_TRANSACTIONS[:6]:
        cat = txn["category"]
        amt_class = "txn-amount-debit" if txn["type"] == "debit" else "txn-amount-credit"
        amt_prefix = "−" if txn["type"] == "debit" else "+"
        fraud_badge = ' <span style="font-size:10px; background:rgba(239,68,68,0.2); color:#f87171; padding:2px 6px; border-radius:6px; margin-left:6px;">FRAUD</span>' if txn.get("fraud") else ""
        st.markdown(f"""
        <div class="txn-row">
            <div>
                <div class="txn-name">{txn["name"]}{fraud_badge}</div>
                <div class="txn-cat">
                    <span class="cat-badge cat-{cat}">{cat}</span>
                </div>
            </div>
            <div style="text-align:right">
                <div class="{amt_class}">{amt_prefix}₹{abs(txn["amount"]):,}</div>
                <div class="txn-date">{txn["date"]}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("→ View all transactions", use_container_width=True):
        st.switch_page("pages/5_Transactions.py")

with col_right:
    # ── Fraud Alerts ──
    st.markdown('<div class="section-header">🚨 Fraud alerts</div>', unsafe_allow_html=True)

    for alert in FRAUD_ALERTS:
        st.markdown(f"""
        <div class="fraud-alert">
            <div class="fraud-alert-title">⚡ Suspicious Transaction</div>
            <div class="fraud-alert-body">
                <strong style="color:#fca5a5">{alert["merchant"]}</strong><br/>
                ₹{alert["amount"]:,} on {alert["date"]}<br/>
                <span style="font-size:11px; opacity:0.8">{alert["reason"]}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    # ── Category Donut ──
    st.markdown('<div class="section-header">🍩 Spend by category</div>', unsafe_allow_html=True)

    categories = ["Food", "Transport", "Bills", "Entertainment", "Other"]
    values     = [8420, 3200, 7800, 2100, 6250]
    colors     = ["#fbbf24", "#60a5fa", "#34d399", "#a78bfa", "#9ca3af"]

    donut = go.Figure(go.Pie(
        labels=categories,
        values=values,
        hole=0.62,
        marker=dict(colors=colors, line=dict(color="#0a0d14", width=3)),
        textinfo="none",
        hovertemplate="<b>%{label}</b><br>₹%{value:,}<extra></extra>",
    ))
    donut.add_annotation(
        text="<b>₹27,770</b>",
        x=0.5, y=0.55,
        font=dict(size=16, color="#f1f5f9", family="JetBrains Mono"),
        showarrow=False,
    )
    donut.add_annotation(
        text="total spent",
        x=0.5, y=0.40,
        font=dict(size=11, color="#6b7280"),
        showarrow=False,
    )
    donut.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=True,
        legend=dict(
            orientation="v",
            font=dict(size=11, color="#94a3b8"),
            bgcolor="rgba(0,0,0,0)",
            x=1.0,
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        height=220,
    )
    st.plotly_chart(donut, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    # ── Quick Actions ──
    st.markdown('<div class="section-header">⚡ Quick actions</div>', unsafe_allow_html=True)

    qa1, qa2 = st.columns(2)
    with qa1:
        if st.button("💬 Chat with AI", use_container_width=True):
            st.switch_page("pages/4_Chat.py")
    with qa2:
        if st.button("📊 Analysis", use_container_width=True):
            st.switch_page("pages/6_Analysis.py")

    qa3, qa4 = st.columns(2)
    with qa3:
        if st.button("🎯 My Goals", use_container_width=True):
            st.switch_page("pages/7_Goals.py")
    with qa4:
        if st.button("📋 Budget", use_container_width=True):
            st.switch_page("pages/8_Budget.py")
