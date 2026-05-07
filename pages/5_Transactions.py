import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="Transactions", page_icon="🧾", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }
.stApp { background: linear-gradient(135deg, #0a0d14 0%, #0d1220 50%, #0a0d14 100%); }

.page-title { font-size: 24px; font-weight: 700; color: #f1f5f9; margin-bottom: 4px; }
.page-sub   { font-size: 13px; color: #6b7280; margin-bottom: 24px; }

.txn-table-header {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
    padding: 10px 18px;
    font-size: 11px;
    font-weight: 600;
    color: #4b5563;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    border-bottom: 1px solid #1e293b;
    margin-bottom: 4px;
}

.txn-row {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
    padding: 14px 18px;
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 10px;
    margin-bottom: 6px;
    align-items: center;
    transition: border-color 0.2s;
}
.txn-row:hover { border-color: #374151; }

.txn-name     { font-size: 14px; font-weight: 500; color: #e2e8f0; }
.txn-meta     { font-size: 11px; color: #4b5563; margin-top: 2px; }
.txn-amount-d { font-family: 'JetBrains Mono', monospace; font-size: 14px; font-weight: 600; color: #f87171; }
.txn-amount-c { font-family: 'JetBrains Mono', monospace; font-size: 14px; font-weight: 600; color: #34d399; }
.txn-date     { font-size: 12px; color: #6b7280; }
.txn-id       { font-family: 'JetBrains Mono', monospace; font-size: 10px; color: #374151; }

.cat-badge { display:inline-block; font-size:10px; font-weight:600; text-transform:uppercase; letter-spacing:0.05em; padding:2px 8px; border-radius:20px; }
.cat-food          { background:rgba(251,191,36,0.15); color:#fbbf24; }
.cat-transport     { background:rgba(59,130,246,0.15); color:#60a5fa; }
.cat-entertainment { background:rgba(167,139,250,0.15); color:#a78bfa; }
.cat-bills         { background:rgba(52,211,153,0.15); color:#34d399; }
.cat-other         { background:rgba(156,163,175,0.15); color:#9ca3af; }

.fraud-badge { display:inline-block; font-size:10px; font-weight:600; padding:2px 7px; border-radius:6px; background:rgba(239,68,68,0.2); color:#f87171; margin-left:6px; }

.filter-bar {
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 16px 20px;
    margin-bottom: 20px;
}

.summary-strip {
    display: flex;
    gap: 24px;
    background: #111827;
    border: 1px solid #1e293b;
    border-radius: 12px;
    padding: 14px 20px;
    margin-bottom: 16px;
    flex-wrap: wrap;
}
.ss-item { text-align: center; }
.ss-label { font-size: 11px; color: #6b7280; text-transform: uppercase; letter-spacing: 0.06em; }
.ss-value { font-family: 'JetBrains Mono', monospace; font-size: 16px; font-weight: 600; color: #f1f5f9; margin-top: 2px; }

#MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─── Mock Data ───────────────────────────────────────────────────────────────
random.seed(42)

merchants = {
    "food":          ["Zomato", "Swiggy", "McDonald's", "Domino's", "BigBasket", "Blinkit", "KFC", "Starbucks"],
    "transport":     ["Uber", "Ola", "Rapido", "Namma Metro", "Indian Railways", "IndiGo"],
    "entertainment": ["Netflix", "Spotify", "BookMyShow", "Amazon Prime", "Disney+", "PVR"],
    "bills":         ["BESCOM Electricity", "Jio Recharge", "Airtel Postpaid", "Society Maintenance", "Gas Bill"],
    "other":         ["Amazon", "Flipkart", "PharmEasy", "Myntra", "Gym Membership"],
}

CATEGORIES = ["food", "transport", "entertainment", "bills", "other"]
amount_ranges = {"food": (150, 900), "transport": (80, 600), "entertainment": (119, 1500), "bills": (500, 5000), "other": (200, 3000)}

transactions = []
base_date = datetime.today()
for i in range(90):
    date = base_date - timedelta(days=i)
    for _ in range(random.randint(1, 4)):
        cat = random.choice(CATEGORIES)
        merchant = random.choice(merchants[cat])
        lo, hi = amount_ranges[cat]
        amount = round(random.uniform(lo, hi), 2)
        is_fraud = amount > 8000 and random.random() < 0.3
        transactions.append({
            "date": date,
            "merchant": merchant,
            "category": cat,
            "amount": -amount,
            "type": "debit",
            "fraud": is_fraud,
            "id": f"TXN{random.randint(100000, 999999)}",
        })

# Two credit transactions
transactions.append({"date": base_date - timedelta(days=1), "merchant": "Salary Credit", "category": "other", "amount": 75000, "type": "credit", "fraud": False, "id": "TXN000001"})
transactions.append({"date": base_date - timedelta(days=31), "merchant": "Salary Credit", "category": "other", "amount": 75000, "type": "credit", "fraud": False, "id": "TXN000002"})
transactions.append({"date": base_date - timedelta(days=61), "merchant": "Salary Credit", "category": "other", "amount": 75000, "type": "credit", "fraud": False, "id": "TXN000003"})

transactions.sort(key=lambda x: x["date"], reverse=True)
df = pd.DataFrame(transactions)

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">🧾 Transactions</div>', unsafe_allow_html=True)
st.markdown('<div class="page-sub">Full history · Last 90 days</div>', unsafe_allow_html=True)

# ─── Filters ─────────────────────────────────────────────────────────────────
with st.container():
    st.markdown('<div class="filter-bar">', unsafe_allow_html=True)
    fc1, fc2, fc3, fc4 = st.columns([2, 2, 2, 2])

    with fc1:
        search = st.text_input("🔍 Search merchant", placeholder="e.g. Zomato, Uber...")

    with fc2:
        category_filter = st.selectbox("Category", ["All"] + [c.capitalize() for c in CATEGORIES])

    with fc3:
        type_filter = st.selectbox("Type", ["All", "Debit", "Credit"])

    with fc4:
        period_filter = st.selectbox("Period", ["Last 30 days", "Last 60 days", "Last 90 days", "This month"])

    st.markdown('</div>', unsafe_allow_html=True)

# ─── Apply Filters ────────────────────────────────────────────────────────────
filtered = df.copy()

if search:
    filtered = filtered[filtered["merchant"].str.contains(search, case=False)]

if category_filter != "All":
    filtered = filtered[filtered["category"] == category_filter.lower()]

if type_filter == "Debit":
    filtered = filtered[filtered["type"] == "debit"]
elif type_filter == "Credit":
    filtered = filtered[filtered["type"] == "credit"]

days_map = {"Last 30 days": 30, "Last 60 days": 60, "Last 90 days": 90, "This month": 31}
cutoff = datetime.today() - timedelta(days=days_map[period_filter])
filtered = filtered[filtered["date"] >= cutoff]

# ─── Summary Strip ───────────────────────────────────────────────────────────
debits  = filtered[filtered["type"] == "debit"]["amount"].sum()
credits = filtered[filtered["type"] == "credit"]["amount"].sum()
frauds  = filtered[filtered["fraud"] == True].shape[0]
count   = len(filtered)

st.markdown(f"""
<div class="summary-strip">
    <div class="ss-item">
        <div class="ss-label">Transactions</div>
        <div class="ss-value">{count}</div>
    </div>
    <div class="ss-item">
        <div class="ss-label">Total Spent</div>
        <div class="ss-value" style="color:#f87171">₹{abs(debits):,.0f}</div>
    </div>
    <div class="ss-item">
        <div class="ss-label">Credits</div>
        <div class="ss-value" style="color:#34d399">₹{credits:,.0f}</div>
    </div>
    <div class="ss-item">
        <div class="ss-label">Net</div>
        <div class="ss-value" style="color:#60a5fa">₹{credits + debits:,.0f}</div>
    </div>
    <div class="ss-item">
        <div class="ss-label">Fraud Flags</div>
        <div class="ss-value" style="color:#f87171">{frauds}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Table Header ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="txn-table-header">
    <div>Merchant</div>
    <div>Category</div>
    <div>Amount</div>
    <div>Date</div>
    <div>Txn ID</div>
</div>
""", unsafe_allow_html=True)

# ─── Transactions List ────────────────────────────────────────────────────────
display_df = filtered.head(50)

for _, row in display_df.iterrows():
    cat = row["category"]
    amt_class = "txn-amount-d" if row["type"] == "debit" else "txn-amount-c"
    amt_prefix = "−" if row["type"] == "debit" else "+"
    fraud_html = '<span class="fraud-badge">FRAUD</span>' if row["fraud"] else ""
    date_str = row["date"].strftime("%b %d, %Y")

    st.markdown(f"""
    <div class="txn-row">
        <div>
            <div class="txn-name">{row["merchant"]}{fraud_html}</div>
        </div>
        <div><span class="cat-badge cat-{cat}">{cat}</span></div>
        <div class="{amt_class}">{amt_prefix}₹{abs(row["amount"]):,.2f}</div>
        <div class="txn-date">{date_str}</div>
        <div class="txn-id">{row["id"]}</div>
    </div>
    """, unsafe_allow_html=True)

if len(filtered) > 50:
    st.markdown(f"""
    <div style="text-align:center; padding:16px; color:#4b5563; font-size:13px;">
        Showing 50 of {len(filtered)} transactions. Use filters to narrow results.
    </div>
    """, unsafe_allow_html=True)
