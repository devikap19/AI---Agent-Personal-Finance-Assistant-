import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Goals", page_icon="🎯", layout="wide")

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

/* Goal Card */
.goal-card {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
}
.goal-card-accent { position: absolute; top: 0; left: 0; right: 0; height: 3px; }

.goal-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 16px; }
.goal-name   { font-size: 16px; font-weight: 600; color: #f1f5f9; }
.goal-target { font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #6b7280; margin-top: 2px; }

.goal-saved  { font-family: 'JetBrains Mono', monospace; font-size: 22px; font-weight: 600; }
.goal-pct    { font-size: 12px; color: #6b7280; margin-top: 2px; }

/* Progress bar */
.progress-wrap { background: #1e293b; border-radius: 4px; height: 6px; margin: 12px 0 8px; overflow: hidden; }
.progress-fill { height: 100%; border-radius: 4px; transition: width 0.4s ease; }

.goal-eta { font-size: 12px; color: #6b7280; display: flex; gap: 16px; }
.goal-eta span { color: #94a3b8; font-weight: 500; }

/* Status badges */
.badge-on-track  { background:rgba(52,211,153,0.15); color:#34d399; font-size:10px; font-weight:600; padding:3px 10px; border-radius:20px; }
.badge-behind    { background:rgba(251,191,36,0.15); color:#fbbf24; font-size:10px; font-weight:600; padding:3px 10px; border-radius:20px; }
.badge-achieved  { background:rgba(59,130,246,0.15); color:#60a5fa; font-size:10px; font-weight:600; padding:3px 10px; border-radius:20px; }

/* Simulator */
.sim-panel {
    background: linear-gradient(145deg, #111827, #0f1929);
    border: 1px solid #1e293b;
    border-radius: 20px;
    padding: 28px;
}
.sim-title { font-size: 18px; font-weight: 600; color: #f1f5f9; margin-bottom: 6px; }
.sim-sub   { font-size: 13px; color: #6b7280; margin-bottom: 24px; }

.sim-result-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 20px; }
.sim-result-card {
    background: #0a0d14;
    border: 1px solid #1e293b;
    border-radius: 12px;
    padding: 16px;
    text-align: center;
}
.src-label { font-size: 11px; color: #6b7280; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; }
.src-value { font-family: 'JetBrains Mono', monospace; font-size: 20px; font-weight: 600; }

.sim-explanation {
    background: rgba(59,130,246,0.06);
    border: 1px solid rgba(59,130,246,0.2);
    border-left: 3px solid #3b82f6;
    border-radius: 10px;
    padding: 14px 18px;
    font-size: 13px;
    color: #bfdbfe;
    line-height: 1.6;
    margin-top: 14px;
}

#MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─── Mock Goals Data ──────────────────────────────────────────────────────────
GOALS = [
    {
        "name": "Emergency Fund",
        "emoji": "🛡️",
        "target": 150000,
        "saved": 87000,
        "monthly": 8000,
        "status": "on_track",
        "eta": "8 months",
        "color": "#34d399",
        "accent": "linear-gradient(90deg, #10b981, #059669)",
    },
    {
        "name": "New Laptop",
        "emoji": "💻",
        "target": 80000,
        "saved": 38000,
        "monthly": 5000,
        "status": "on_track",
        "eta": "9 months",
        "color": "#60a5fa",
        "accent": "linear-gradient(90deg, #3b82f6, #2563eb)",
    },
    {
        "name": "Goa Trip",
        "emoji": "✈️",
        "target": 35000,
        "saved": 12000,
        "monthly": 2000,
        "status": "behind",
        "eta": "12 months",
        "color": "#fbbf24",
        "accent": "linear-gradient(90deg, #f59e0b, #d97706)",
    },
    {
        "name": "New Phone",
        "emoji": "📱",
        "target": 40000,
        "saved": 40000,
        "monthly": 0,
        "status": "achieved",
        "eta": "Completed!",
        "color": "#a78bfa",
        "accent": "linear-gradient(90deg, #8b5cf6, #7c3aed)",
    },
]

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">🎯 Financial Goals</div>', unsafe_allow_html=True)
st.markdown('<div class="page-sub">Track progress · Simulate scenarios · Stay on target</div>', unsafe_allow_html=True)

# ─── Add Goal ─────────────────────────────────────────────────────────────────
with st.expander("➕ Add New Goal", expanded=False):
    ng1, ng2, ng3 = st.columns(3)
    with ng1:
        new_name = st.text_input("Goal name", placeholder="e.g. Emergency Fund")
    with ng2:
        new_target = st.number_input("Target amount (₹)", min_value=1000, value=50000, step=1000)
    with ng3:
        new_monthly = st.number_input("Monthly savings (₹)", min_value=100, value=3000, step=100)
    if st.button("Create Goal", use_container_width=True):
        st.success(f"Goal '{new_name}' added! (Mock — connect to MongoDB to persist)")

# ─── Goals Grid ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📌 Active goals</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="medium")
cols = [col1, col2]

for i, goal in enumerate(GOALS):
    pct = min(100, int(goal["saved"] / goal["target"] * 100))
    status_badge = {
        "on_track": '<span class="badge-on-track">On Track</span>',
        "behind":   '<span class="badge-behind">Behind</span>',
        "achieved": '<span class="badge-achieved">✓ Achieved</span>',
    }[goal["status"]]

    remaining = goal["target"] - goal["saved"]

    with cols[i % 2]:
        st.markdown(f"""
        <div class="goal-card">
            <div class="goal-card-accent" style="background:{goal['accent']}"></div>
            <div class="goal-header">
                <div>
                    <div class="goal-name">{goal['emoji']} {goal['name']}</div>
                    <div class="goal-target">Target: ₹{goal['target']:,}</div>
                </div>
                {status_badge}
            </div>
            <div class="goal-saved" style="color:{goal['color']}">₹{goal['saved']:,}</div>
            <div class="goal-pct">{pct}% saved · ₹{remaining:,} to go</div>
            <div class="progress-wrap">
                <div class="progress-fill" style="width:{pct}%; background:{goal['accent']};"></div>
            </div>
            <div class="goal-eta">
                ETA: <span>{goal['eta']}</span> &nbsp;|&nbsp;
                Monthly: <span>₹{goal['monthly']:,}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ─── What-If Simulator ────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🔮 What-if simulator</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="sim-panel">', unsafe_allow_html=True)
    st.markdown('<div class="sim-title">Financial Scenario Simulator</div>', unsafe_allow_html=True)
    st.markdown('<div class="sim-sub">Ask "Can I afford X?" and get an AI-powered financial analysis</div>', unsafe_allow_html=True)

    s1, s2, s3 = st.columns(3)
    with s1:
        sim_amount = st.number_input("Purchase amount (₹)", min_value=1000, value=40000, step=1000)
    with s2:
        sim_balance = st.number_input("Current balance (₹)", min_value=0, value=47230, step=1000)
    with s3:
        sim_monthly_surplus = st.number_input("Monthly surplus (₹)", min_value=0, value=28000, step=1000)

    simulate = st.button("🚀 Run Simulation", use_container_width=True)

    if simulate or True:  # always show result for demo
        can_afford = sim_balance >= sim_amount
        balance_after = sim_balance - sim_amount
        months_to_save = max(0, sim_amount / sim_monthly_surplus) if sim_monthly_surplus > 0 else 999
        safe_to_buy = balance_after >= sim_monthly_surplus  # keep 1 month buffer

        afford_color = "#34d399" if can_afford else "#f87171"
        afford_text  = "Yes ✓" if can_afford else "No ✗"
        safe_color   = "#34d399" if safe_to_buy else "#fbbf24"
        safe_text    = "Safe" if safe_to_buy else "Risky"

        st.markdown(f"""
        <div class="sim-result-grid">
            <div class="sim-result-card">
                <div class="src-label">Can Afford?</div>
                <div class="src-value" style="color:{afford_color}">{afford_text}</div>
            </div>
            <div class="sim-result-card">
                <div class="src-label">Balance After</div>
                <div class="src-value" style="color:#60a5fa; font-size:16px">₹{balance_after:,.0f}</div>
            </div>
            <div class="sim-result-card">
                <div class="src-label">Financial Safety</div>
                <div class="src-value" style="color:{safe_color}; font-size:16px">{safe_text}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if can_afford and safe_to_buy:
            explanation = f"You have enough to buy this right now. After the purchase, you'd have <b>₹{balance_after:,.0f}</b> remaining, which is greater than your monthly surplus — a healthy buffer. Go for it!"
        elif can_afford and not safe_to_buy:
            explanation = f"You technically have enough, but you'd only have <b>₹{balance_after:,.0f}</b> left — less than one month's income. This is risky. Consider saving for <b>{months_to_save:.1f} more months</b> to buy comfortably."
        else:
            explanation = f"You're short by <b>₹{abs(balance_after):,.0f}</b>. At your current savings rate of ₹{sim_monthly_surplus:,}/month, you can afford this in <b>{months_to_save:.1f} months</b>."

        st.markdown(f'<div class="sim-explanation">💬 {explanation}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
