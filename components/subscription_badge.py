import streamlit as st

def render_subscription_badge(name: str, amount: float, frequency: str, next_date: str):
    """Renders a subscription display card with badge."""
    st.markdown(f"""
    <div style="
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 8px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    ">
        <div>
            <div style="font-size:14px; font-weight:600; color:#e2e8f0;">{name}</div>
            <div style="font-size:11px; color:#6b7280; margin-top:2px;">Next: {next_date}</div>
            <span style="display:inline-block; font-size:10px; font-weight:600; background:rgba(167,139,250,0.15); color:#a78bfa; padding:2px 8px; border-radius:20px; margin-top:4px;">{frequency}</span>
        </div>
        <div style="font-family:'JetBrains Mono', monospace; font-size:16px; font-weight:600; color:#a78bfa;">₹{amount:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)
