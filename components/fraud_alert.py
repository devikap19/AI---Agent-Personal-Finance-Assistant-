import streamlit as st

def render_fraud_alert(merchant: str, amount: float, date: str, reason: str):
    """Renders a red fraud alert banner component."""
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(220,38,38,0.08));
        border: 1px solid rgba(239,68,68,0.4);
        border-left: 4px solid #ef4444;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 12px;
    ">
        <div style="font-size:13px; font-weight:600; color:#fca5a5; margin-bottom:6px; display:flex; align-items:center; gap:8px;">
            ⚡ Suspicious Transaction Detected
        </div>
        <div style="font-size:13px; color:#f87171; line-height:1.5;">
            <b style="color:#fca5a5">{merchant}</b><br/>
            Amount: ₹{amount:,} · Date: {date}<br/>
            <span style="font-size:11px; opacity:0.8">{reason}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
