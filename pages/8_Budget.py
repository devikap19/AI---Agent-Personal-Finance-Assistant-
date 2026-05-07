import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Budget", page_icon="📋", layout="wide")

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
    margin: 24px 0 14px; display: flex; align-items: center; gap: 8px;
}
.section-header::after { content: ''; flex: 1; height: 1px; background: #1e293b; }

/* Budget Category Card */
.budget-card {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.bc-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
.bc-name   { font-size: 15px; font-weight: 600; color: #e2e8f0; }
.bc-amounts {
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    color: #6b7280;
}
.bc-amounts span { font-size: 16px; font-weight: 600; }

.progress-track { background: #1e293b; border-radius: 6px; height: 8px; overflow: hidden; position: relative; }
.progress-fill  { height: 100%; border-radius: 6px; transition: width 0.5s ease; }

.bc-footer { display: flex; justify-content: space-between; margin-top: 8px; font-size: 11px; color: #4b5563; }
.bc-footer .safe     { color: #34d399; font-weight: 600; }
.bc-footer .warning  { color: #fbbf24; font-weight: 600; }
.bc-footer .over     { color: #f87171; font-weight: 600; }

/* Total Budget Card */
.total-card {
    background: linear-gradient(145deg, #111827, #1a2235);
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 24px;
}
.tc-title { font-size: 13px; color: #6b7280; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 6px; }
.tc-value { font-family: 'JetBrains Mono', monospace; font-size: 28px; font-weight: 700; }
.tc-sub   { font-size: 12px; color: #6b7280; margin-top: 4px; }

/* Budget Form */
.budget-form {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 24px;
}

.tip-card {
    background: rgba(251,191,36,0.08);
    border: 1px solid rgba(251,191,36,0.2);
    border-left: 3px solid #fbbf24;
    border-radius: 10px;
    padding: 12px 16px;
    margin-bottom: 10px;
    font-size: 13px;
    color: #fde68a;
}

#MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─── Default Budget State ─────────────────────────────────────────────────────
CATEGORIES = ["food", "transport", "entertainment", "bills", "other"]
CAT_EMOJIS = {"food": "🍔", "transport": "🚗", "entertainment": "🎬", "bills": "💡", "other": "📦"}
CAT_COLORS = {"food": "#fbbf24", "transport": "#60a5fa", "entertainment": "#a78bfa", "bills": "#34d399", "other": "#9ca3af"}

SPENT = {"food": 8420, "transport": 3200, "entertainment": 2100, "bills": 7800, "other": 6250}

if "budgets" not in st.session_state:
    st.session_state.budgets = {"food": 10000, "transport": 4000, "entertainment": 3000, "bills": 8000, "other": 8000}

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">📋 Budget Manager</div>', unsafe_allow_html=True)
st.markdown('<div class="page-sub">Set spending limits · Track vs budget · Stay in control</div>', unsafe_allow_html=True)

# ─── Layout ──────────────────────────────────────────────────────────────────
col_cards, col_right = st.columns([3, 2], gap="large")

with col_cards:
    # ── Budget progress per category ──
    st.markdown('<div class="section-header">📊 Category budgets</div>', unsafe_allow_html=True)

    for cat in CATEGORIES:
        budget  = st.session_state.budgets[cat]
        spent   = SPENT[cat]
        pct     = min(100, int(spent / budget * 100)) if budget > 0 else 0
        remaining = budget - spent
        color   = CAT_COLORS[cat]

        if pct >= 100:
            bar_color = "#ef4444"
            status_class = "over"
            status_text  = f"₹{abs(remaining):,} over budget!"
        elif pct >= 80:
            bar_color = "#f59e0b"
            status_class = "warning"
            status_text  = f"₹{remaining:,} remaining — careful!"
        else:
            bar_color = color
            status_class = "safe"
            status_text  = f"₹{remaining:,} remaining"

        st.markdown(f"""
        <div class="budget-card">
            <div class="bc-header">
                <div class="bc-name">{CAT_EMOJIS[cat]} {cat.capitalize()}</div>
                <div class="bc-amounts">
                    <span style="color:{bar_color}">₹{spent:,}</span>
                    <span style="color:#4b5563"> / ₹{budget:,}</span>
                </div>
            </div>
            <div class="progress-track">
                <div class="progress-fill" style="width:{pct}%; background:{bar_color};"></div>
            </div>
            <div class="bc-footer">
                <span class="{status_class}">{status_text}</span>
                <span>{pct}% used</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Grouped Bar Chart ──
    st.markdown('<div class="section-header">📈 Spend vs limit — visual comparison</div>', unsafe_allow_html=True)

    cat_labels  = [c.capitalize() for c in CATEGORIES]
    spent_vals  = [SPENT[c] for c in CATEGORIES]
    budget_vals = [st.session_state.budgets[c] for c in CATEGORIES]
    bar_colors  = ["#ef4444" if s > b else CAT_COLORS[c] for s, b, c in zip(spent_vals, budget_vals, CATEGORIES)]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Budget limit", x=cat_labels, y=budget_vals,
        marker_color="rgba(255,255,255,0.07)",
        marker_line=dict(color="rgba(255,255,255,0.15)", width=1),
        text=[f"₹{v:,}" for v in budget_vals],
        textfont=dict(size=10, color="#4b5563"),
        textposition="outside",
    ))
    fig.add_trace(go.Bar(
        name="Spent", x=cat_labels, y=spent_vals,
        marker_color=bar_colors,
        text=[f"₹{v:,}" for v in spent_vals],
        textfont=dict(size=10, color="#94a3b8"),
        textposition="outside",
    ))
    fig.update_layout(
        barmode="group",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        height=280, margin=dict(l=0, r=0, t=24, b=0),
        xaxis=dict(tickfont=dict(size=11, color="#6b7280"), gridcolor="rgba(0,0,0,0)"),
        yaxis=dict(tickfont=dict(size=11, color="#6b7280"), gridcolor="rgba(255,255,255,0.04)", tickformat="₹,.0f"),
        legend=dict(font=dict(size=11, color="#94a3b8"), bgcolor="rgba(0,0,0,0)"),
        bargap=0.2, bargroupgap=0.05,
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with col_right:
    # ── Totals ──
    total_budget = sum(st.session_state.budgets.values())
    total_spent  = sum(SPENT.values())
    total_pct    = int(total_spent / total_budget * 100) if total_budget > 0 else 0
    total_rem    = total_budget - total_spent

    st.markdown('<div class="section-header">💰 Overall budget</div>', unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    with m1:
        st.markdown(f"""
        <div class="total-card">
            <div class="tc-title">Total Budget</div>
            <div class="tc-value" style="color:#f1f5f9">₹{total_budget:,}</div>
            <div class="tc-sub">monthly limit</div>
        </div>
        """, unsafe_allow_html=True)
    with m2:
        color = "#34d399" if total_rem > 0 else "#f87171"
        st.markdown(f"""
        <div class="total-card">
            <div class="tc-title">Remaining</div>
            <div class="tc-value" style="color:{color}">₹{abs(total_rem):,}</div>
            <div class="tc-sub">{'left to spend' if total_rem > 0 else 'over budget!'}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── Set Budget Form ──
    st.markdown('<div class="section-header">⚙️ Adjust limits</div>', unsafe_allow_html=True)

    with st.container():
        st.markdown('<div class="budget-form">', unsafe_allow_html=True)

        new_budgets = {}
        for cat in CATEGORIES:
            new_budgets[cat] = st.number_input(
                f"{CAT_EMOJIS[cat]} {cat.capitalize()} (₹)",
                min_value=0,
                value=st.session_state.budgets[cat],
                step=500,
                key=f"budget_{cat}",
            )

        if st.button("💾 Save Budget Limits", use_container_width=True):
            st.session_state.budgets = new_budgets
            st.success("Budget limits updated!")
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    # ── Tips ──
    st.markdown('<div class="section-header">💡 Budget tips</div>', unsafe_allow_html=True)

    tips = [
        "🍔 <b>Food is over budget.</b> Try meal prepping on weekends — saves ₹2,000-3,000/month on average.",
        "✅ <b>Bills are under control.</b> Your electricity usage dropped 18% this month!",
        "⚠️ <b>Entertainment on track</b> — but you have Netflix + Prime. Cancelling one saves ₹649/month.",
    ]
    for tip in tips:
        st.markdown(f'<div class="tip-card">{tip}</div>', unsafe_allow_html=True)
