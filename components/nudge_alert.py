import streamlit as st

def render_nudge_alert(message: str, title: str = "Spending Insight"):
    """Renders a blue informational nudge alert component."""
    st.markdown(f"""
    <div style="
        background: rgba(59,130,246,0.08);
        border: 1px solid rgba(59,130,246,0.25);
        border-left: 3px solid #3b82f6;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 10px;
    ">
        <div style="font-size:12px; font-weight:600; color:#93c5fd; text-transform:uppercase; letter-spacing:0.06em; margin-bottom:6px;">
            💡 {title}
        </div>
        <div style="font-size:13px; color:#bfdbfe; line-height:1.5;">{message}</div>
    </div>
    """, unsafe_allow_html=True)
