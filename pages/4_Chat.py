import streamlit as st
import time

st.set_page_config(page_title="AI Chat", page_icon="💬", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }

.stApp { background: linear-gradient(135deg, #0a0d14 0%, #0d1220 50%, #0a0d14 100%); }

/* Chat bubbles */
.chat-user {
    background: linear-gradient(135deg, #1e3a5f, #1a3255);
    border: 1px solid #2563eb40;
    border-radius: 18px 18px 4px 18px;
    padding: 12px 18px;
    margin: 8px 0 8px 15%;
    font-size: 14px;
    color: #e2e8f0;
    line-height: 1.5;
}

.chat-ai-wrap {
    margin: 8px 15% 8px 0;
}

.chat-ai-name {
    font-size: 11px;
    font-weight: 600;
    color: #6b7280;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
    margin-left: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
}

.chat-ai {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 4px 18px 18px 18px;
    padding: 14px 18px;
    font-size: 14px;
    color: #cbd5e1;
    line-height: 1.6;
}

/* Success card */
.success-card {
    background: linear-gradient(135deg, rgba(16,185,129,0.12), rgba(5,150,105,0.06));
    border: 1px solid rgba(16,185,129,0.3);
    border-left: 3px solid #10b981;
    border-radius: 10px;
    padding: 14px 18px;
    margin-top: 10px;
}
.success-card-title { font-size: 12px; font-weight: 600; color: #6ee7b7; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; }
.success-card-body  { font-size: 13px; color: #a7f3d0; }

/* Nudge card */
.nudge-card {
    background: rgba(59,130,246,0.08);
    border: 1px solid rgba(59,130,246,0.25);
    border-left: 3px solid #3b82f6;
    border-radius: 10px;
    padding: 14px 18px;
    margin-top: 8px;
}
.nudge-card-title { font-size: 12px; font-weight: 600; color: #93c5fd; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; }
.nudge-card-body  { font-size: 13px; color: #bfdbfe; }

/* Goal simulation card */
.sim-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 12px;
}
.sim-card {
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 10px;
    padding: 12px;
    text-align: center;
}
.sim-label { font-size: 11px; color: #6b7280; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 4px; }
.sim-value { font-family: 'JetBrains Mono', monospace; font-size: 20px; font-weight: 600; }
.sim-yes   { color: #34d399; }
.sim-no    { color: #f87171; }
.sim-months{ color: #fbbf24; }

/* Thinking animation */
.thinking-dots {
    display: flex;
    gap: 5px;
    align-items: center;
    padding: 4px 0;
}
.thinking-dots span {
    width: 6px; height: 6px;
    background: #4b5563;
    border-radius: 50%;
    animation: bounce 1.2s infinite;
}
.thinking-dots span:nth-child(2) { animation-delay: 0.2s; }
.thinking-dots span:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce {
    0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
    40% { transform: scale(1); opacity: 1; }
}

/* Suggestion chips */
.chips-wrap { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }
.chip {
    background: #111827;
    border: 1px solid #1e293b;
    color: #94a3b8;
    font-size: 12px;
    padding: 6px 14px;
    border-radius: 20px;
    cursor: pointer;
    transition: all 0.2s;
    font-family: 'Space Grotesk', sans-serif;
}
.chip:hover { background: #1e293b; border-color: #374151; color: #e2e8f0; }

/* Chat page layout */
.chat-header {
    background: linear-gradient(135deg, #111827, #1a2235);
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 16px;
}

.ai-avatar {
    width: 44px; height: 44px;
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
}

.chat-input-area {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 16px;
    padding: 4px 4px 4px 16px;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─── Session State ───────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "greeting",
        }
    ]

# ─── Mock AI Responses ───────────────────────────────────────────────────────
def get_mock_response(user_input: str) -> dict:
    text = user_input.lower()

    if any(kw in text for kw in ["spent", "spend", "paid", "bought", "zomato", "swiggy", "uber"]):
        return {"type": "expense_logged", "input": user_input}

    if any(kw in text for kw in ["summary", "this month", "my spending", "how much", "analysis", "breakdown"]):
        return {"type": "analysis"}

    if any(kw in text for kw in ["afford", "can i buy", "phone", "laptop", "trip", "vacation", "goal"]):
        return {"type": "goal_sim", "input": user_input}

    if any(kw in text for kw in ["fraud", "suspicious", "flag", "alert"]):
        return {"type": "fraud_info"}

    return {"type": "general", "input": user_input}


def render_response(resp: dict):
    if resp["type"] == "greeting":
        st.markdown("""
        <div class="chat-ai-wrap">
            <div class="chat-ai-name">🤖 Finance AI</div>
            <div class="chat-ai">
                Hey there! I'm your personal finance assistant. I can help you:<br><br>
                • <b>Log expenses</b> — just tell me what you spent<br>
                • <b>Analyze spending</b> — ask for summaries or breakdowns<br>
                • <b>Simulate goals</b> — "Can I afford a ₹40,000 phone?"<br>
                • <b>Detect issues</b> — I'll flag fraud and subscriptions<br><br>
                What's on your mind?
            </div>
        </div>
        """, unsafe_allow_html=True)

    elif resp["type"] == "expense_logged":
        st.markdown(f"""
        <div class="chat-ai-wrap">
            <div class="chat-ai-name">🤖 Finance AI</div>
            <div class="chat-ai">Got it! I've logged that transaction.</div>
            <div class="success-card">
                <div class="success-card-title">✅ Transaction Recorded</div>
                <div class="success-card-body">
                    <b>Merchant:</b> Zomato &nbsp;|&nbsp; <b>Amount:</b> ₹450 &nbsp;|&nbsp; <b>Category:</b> Food
                </div>
            </div>
            <div class="nudge-card" style="margin-top:8px">
                <div class="nudge-card-title">💡 Spending Insight</div>
                <div class="nudge-card-body">
                    You've spent <b>₹2,840 on food</b> this week — that's 12% above your weekly average. 
                    Your food budget allows ₹8,000/month; you're at ₹6,200 with 10 days left.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    elif resp["type"] == "analysis":
        st.markdown("""
        <div class="chat-ai-wrap">
            <div class="chat-ai-name">🤖 Finance AI</div>
            <div class="chat-ai">
                Here's your December spending breakdown so far:
            </div>
        </div>
        """, unsafe_allow_html=True)

        import plotly.graph_objects as go
        fig = go.Figure(go.Bar(
            x=["Food", "Bills", "Transport", "Entertainment", "Other"],
            y=[8420, 7800, 3200, 2100, 6250],
            marker_color=["#fbbf24", "#34d399", "#60a5fa", "#a78bfa", "#9ca3af"],
            text=["₹8,420", "₹7,800", "₹3,200", "₹2,100", "₹6,250"],
            textposition="outside",
            textfont=dict(size=11, color="#94a3b8"),
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            height=200, margin=dict(l=0, r=0, t=20, b=0),
            xaxis=dict(tickfont=dict(size=11, color="#6b7280"), gridcolor="rgba(0,0,0,0)"),
            yaxis=dict(tickfont=dict(size=11, color="#6b7280"), gridcolor="rgba(255,255,255,0.04)", tickformat="₹,.0f"),
            showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown("""
        <div class="nudge-card">
            <div class="nudge-card-title">📊 Summary</div>
            <div class="nudge-card-body">
                Total spend: <b>₹27,770</b> | Budget: ₹40,000 | Remaining: <b>₹12,230</b><br>
                Food is your biggest category this month. You're on track! 🎯
            </div>
        </div>
        """, unsafe_allow_html=True)

    elif resp["type"] == "goal_sim":
        st.markdown("""
        <div class="chat-ai-wrap">
            <div class="chat-ai-name">🤖 Finance AI</div>
            <div class="chat-ai">
                Let me run a simulation for a ₹40,000 purchase...
            </div>
            <div class="sim-grid">
                <div class="sim-card">
                    <div class="sim-label">Can Afford?</div>
                    <div class="sim-value sim-yes">Yes ✓</div>
                </div>
                <div class="sim-card">
                    <div class="sim-label">Months to Save</div>
                    <div class="sim-value sim-months">0.6</div>
                </div>
                <div class="sim-card">
                    <div class="sim-label">Balance After</div>
                    <div class="sim-value" style="color:#60a5fa; font-size:16px">₹7,230</div>
                </div>
                <div class="sim-card">
                    <div class="sim-label">Monthly Surplus</div>
                    <div class="sim-value" style="color:#a78bfa; font-size:16px">₹28,000</div>
                </div>
            </div>
            <div class="nudge-card" style="margin-top:10px">
                <div class="nudge-card-title">💡 Recommendation</div>
                <div class="nudge-card-body">
                    You can technically afford it, but you'd be left with only ₹7,230. 
                    Consider waiting 3 weeks to build a safer cushion before buying.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    elif resp["type"] == "fraud_info":
        st.markdown("""
        <div class="chat-ai-wrap">
            <div class="chat-ai-name">🤖 Finance AI</div>
            <div class="chat-ai">
                I detected <b>2 suspicious transactions</b> this month. Both were flagged because they exceeded 
                3× your average daily spend. You can review them in the Analysis page or on your Dashboard.
            </div>
            <div style="background:rgba(239,68,68,0.1); border:1px solid rgba(239,68,68,0.3); border-left:3px solid #ef4444; border-radius:10px; padding:12px 16px; margin-top:10px;">
                <div style="font-size:12px; font-weight:600; color:#fca5a5; margin-bottom:6px; text-transform:uppercase; letter-spacing:0.06em;">🚨 Flagged Transactions</div>
                <div style="font-size:13px; color:#f87171;">• ₹12,000 — Unknown Merchant (Dec 10) — 3.8× average<br>• ₹15,000 — International Transfer (Dec 7) — 4.1× average</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown(f"""
        <div class="chat-ai-wrap">
            <div class="chat-ai-name">🤖 Finance AI</div>
            <div class="chat-ai">
                I understand you're asking about <em>"{resp.get('input', '...')}"</em>. 
                Try asking me to log an expense, show your spending summary, or simulate a goal like 
                "Can I afford a ₹25,000 trip?"
            </div>
        </div>
        """, unsafe_allow_html=True)


# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="chat-header">
    <div class="ai-avatar">🤖</div>
    <div>
        <div style="font-size:16px; font-weight:600; color:#f1f5f9;">Finance AI Assistant</div>
        <div style="font-size:12px; color:#6b7280;">Powered by Gemini + Groq · Multi-agent · LangGraph</div>
    </div>
    <div style="margin-left:auto; display:flex; align-items:center; gap:8px;">
        <div style="width:8px; height:8px; background:#10b981; border-radius:50%;"></div>
        <span style="font-size:12px; color:#10b981; font-weight:500;">Online</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Suggestion Chips ────────────────────────────────────────────────────────
st.markdown("""
<div class="chips-wrap">
    <button class="chip" onclick="">💸 I spent ₹450 on Zomato</button>
    <button class="chip" onclick="">📊 Show my spending this month</button>
    <button class="chip" onclick="">🎯 Can I afford a ₹40,000 phone?</button>
    <button class="chip" onclick="">🚨 Any fraud alerts?</button>
</div>
""", unsafe_allow_html=True)

# ─── Chat Messages ────────────────────────────────────────────────────────────
chat_container = st.container()

with chat_container:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-user">{msg["content"]}</div>', unsafe_allow_html=True)
        else:
            render_response({"type": msg["content"]} if msg["content"] in ["greeting", "expense_logged", "analysis", "goal_sim", "fraud_info"] else {"type": "general", "input": msg["content"]})

# ─── Input Bar ───────────────────────────────────────────────────────────────
st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

col_input, col_ocr = st.columns([5, 1])

with col_input:
    user_input = st.chat_input("Type what you spent, ask a question, or request analysis...")

with col_ocr:
    uploaded_bill = st.file_uploader("📷 Bill", type=["png", "jpg", "jpeg"], label_visibility="collapsed")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    resp = get_mock_response(user_input)

    with st.spinner(""):
        time.sleep(0.6)

    st.session_state.messages.append({"role": "assistant", "content": resp["type"]})
    st.rerun()

if uploaded_bill:
    st.session_state.messages.append({"role": "user", "content": "📷 Uploaded a bill image for OCR processing..."})
    st.session_state.messages.append({"role": "assistant", "content": "expense_logged"})
    st.rerun()
