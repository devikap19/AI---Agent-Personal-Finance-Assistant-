"""
Transaction display components for Streamlit pages.
"""

import streamlit as st
from datetime import datetime
from typing import List, Dict


# ── Category Icons ────────────────────────────────────────────────────────────

CATEGORY_ICONS = {
    "food":          "🍔",
    "transport":     "🚗",
    "entertainment": "🎬",
    "bills":         "📋",
    "other":         "📦",
}

CATEGORY_COLORS = {
    "food":          "#DBEAFE",
    "transport":     "#D1FAE5",
    "entertainment": "#EDE9FE",
    "bills":         "#FEF3C7",
    "other":         "#F3F4F6",
}


# ── Single Transaction Row ────────────────────────────────────────────────────

def render_transaction_row(txn: Dict):
    """
    Render one transaction as a compact styled row.
    Shows icon, merchant, category, date, amount, and any flags.
    """
    icon     = CATEGORY_ICONS.get(txn.get("category", "other"), "📦")
    merchant = txn.get("merchant", "Unknown")
    category = txn.get("category", "other").title()
    amount   = txn.get("amount", 0)
    date     = txn.get("date")
    is_sus   = txn.get("is_suspicious", False)
    is_sub   = txn.get("is_subscription", False)

    # Format date
    if isinstance(date, datetime):
        date_str = date.strftime("%d %b %Y")
    elif isinstance(date, str):
        date_str = date[:10]
    else:
        date_str = "Unknown date"

    # Build flag badges
    flags = ""
    if is_sus:
        flags += " 🚨"
    if is_sub:
        flags += " 🔁"

    col1, col2, col3 = st.columns([0.6, 2.5, 1])
    with col1:
        st.markdown(f"<div style='font-size:1.6rem;text-align:center'>{icon}</div>",
                    unsafe_allow_html=True)
    with col2:
        st.markdown(
            f"**{merchant}**{flags}  \n"
            f"<span style='color:#6B7280;font-size:0.85rem'>{category} · {date_str}</span>",
            unsafe_allow_html=True
        )
    with col3:
        color = "#DC2626" if is_sus else "#1F2937"
        st.markdown(
            f"<div style='text-align:right;font-weight:600;color:{color}'>₹{amount:,.0f}</div>",
            unsafe_allow_html=True
        )
    st.divider()


# ── Transaction Table (DataFrame style) ──────────────────────────────────────

def render_transaction_table(transactions: List[Dict]):
    """
    Render a clean dataframe of all transactions.
    Used on the Transactions page for filtering and sorting.
    """
    import pandas as pd

    if not transactions:
        st.info("No transactions found.")
        return

    rows = []
    for txn in transactions:
        date = txn.get("date")
        date_str = date.strftime("%Y-%m-%d") if isinstance(date, datetime) else str(date)[:10]

        rows.append({
            "Date":     date_str,
            "Merchant": txn.get("merchant", "Unknown"),
            "Category": txn.get("category", "other").title(),
            "Amount":   f"₹{txn.get('amount', 0):,.0f}",
            "Method":   txn.get("input_method", "manual"),
            "Flags":    (
                ("🚨 " if txn.get("is_suspicious") else "") +
                ("🔁 " if txn.get("is_subscription") else "")
            ).strip() or "—"
        })

    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)


# ── Recent Transactions (Dashboard) ──────────────────────────────────────────

def render_recent_transactions(transactions: List[Dict], limit: int = 8):
    """
    Render the last N transactions as compact rows.
    Used on the Dashboard page.
    """
    if not transactions:
        st.info("No transactions yet. Start by adding an expense in the Chat page.")
        return

    # Sort by date descending, take latest N
    def get_date(t):
        d = t.get("date")
        return d if isinstance(d, datetime) else datetime.min

    sorted_txns = sorted(transactions, key=get_date, reverse=True)[:limit]

    for txn in sorted_txns:
        render_transaction_row(txn)
