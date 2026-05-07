import streamlit as st

st.set_page_config(
    page_title="FinanceAI",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');
html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }

.stApp { background: linear-gradient(135deg, #0a0d14 0%, #0d1220 50%, #0a0d14 100%); }

.hero {
    text-align: center;
    padding: 60px 20px 40px;
}

.hero-badge {
    display: inline-block;
    background: rgba(59,130,246,0.15);
    border: 1px solid rgba(59,130,246,0.3);
    color: #60a5fa;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    padding: 6px 18px;
    border-radius: 20px;
    margin-bottom: 24px;
}

.hero-title {
    font-size: 52px;
    font-weight: 800;
    color: #f1f5f9;
    line-height: 1.1;
    margin-bottom: 16px;
}

.hero-title span {
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-sub {
    font-size: 18px;
    color: #94a3b8;
    max-width: 560px;
    margin: 0 auto 40px;
    line-height: 1.6;
}

.features-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    max-width: 900px;
    margin: 0 auto 48px;
}

.feature-card {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 24px;
    text-align: left;
    transition: border-color 0.2s;
}

.feature-card:hover { border-color: #374151; }

.feature-icon {
    font-size: 28px;
    margin-bottom: 12px;
    display: block;
}

.feature-name { font-size: 15px; font-weight: 600; color: #f1f5f9; margin-bottom: 6px; }
.feature-desc { font-size: 13px; color: #6b7280; line-height: 1.5; }

.tech-stack {
    display: flex;
    justify-content: center;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 48px;
}

.tech-badge {
    background: #1e293b;
    color: #94a3b8;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 12px;
    border-radius: 20px;
    border: 1px solid #374151;
}

#MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: #0d1220 !important;
    border-right: 1px solid #1e293b !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-badge">🤖 Multi-Agent AI · LangGraph</div>
    <div class="hero-title">Your money,<br><span>intelligently managed</span></div>
    <div class="hero-sub">
        A conversational AI assistant that tracks spending, detects fraud,
        and guides your financial decisions — all through natural language.
    </div>
</div>

<div class="features-grid">
    <div class="feature-card">
        <span class="feature-icon">💬</span>
        <div class="feature-name">Chat to Track</div>
        <div class="feature-desc">Just type "I spent ₹450 on Zomato" — no forms, no dropdowns, no friction.</div>
    </div>
    <div class="feature-card">
        <span class="feature-icon">🕵️</span>
        <div class="feature-name">Fraud Detection</div>
        <div class="feature-desc">Automatically flags transactions that are 3× above your daily average.</div>
    </div>
    <div class="feature-card">
        <span class="feature-icon">🔁</span>
        <div class="feature-name">Subscription Radar</div>
        <div class="feature-desc">Detects Netflix, Spotify, and other recurring charges automatically.</div>
    </div>
    <div class="feature-card">
        <span class="feature-icon">📊</span>
        <div class="feature-name">Spending Analysis</div>
        <div class="feature-desc">Pie charts, trends, and predictions for how the month will end.</div>
    </div>
    <div class="feature-card">
        <span class="feature-icon">🎯</span>
        <div class="feature-name">Goal Simulator</div>
        <div class="feature-desc">Ask "Can I afford a ₹40,000 phone?" and get a full financial simulation.</div>
    </div>
    <div class="feature-card">
        <span class="feature-icon">🤖</span>
        <div class="feature-name">Multi-Agent AI</div>
        <div class="feature-desc">LangGraph routes every message to the right specialist agent automatically.</div>
    </div>
</div>

<div class="tech-stack">
    <span class="tech-badge">Streamlit</span>
    <span class="tech-badge">LangGraph</span>
    <span class="tech-badge">Google Gemini</span>
    <span class="tech-badge">Groq + Llama 3.1</span>
    <span class="tech-badge">MongoDB</span>
    <span class="tech-badge">Plotly</span>
    <span class="tech-badge">Tesseract OCR</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🚀  Get Started — Go to Dashboard", use_container_width=True):
        st.switch_page("pages/3_Dashboard.py")
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    if st.button("💬  Try the AI Chat", use_container_width=True):
        st.switch_page("pages/4_Chat.py")
