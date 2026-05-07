"""
Pure math functions — no LLM, no DB calls.
All functions take plain Python dicts/lists and return plain Python dicts/lists.
Person 2's agents call these. Person 4's pages also call these directly.
Unit testable without any external dependencies.
"""

from datetime import datetime, timedelta
from collections import defaultdict
from typing import List, Dict, Any


# ── Category Breakdown ────────────────────────────────────────────────────────

def get_category_breakdown(transactions: List[Dict]) -> Dict[str, float]:
    """
    Returns total spent per category.

    Input:  list of transaction dicts
    Output: { "food": 3200.0, "transport": 1500.0, ... }
    """
    breakdown = defaultdict(float)
    for txn in transactions:
        category = txn.get("category", "other")
        amount   = txn.get("amount", 0)
        breakdown[category] += amount

    # Ensure all 5 categories always present (even if zero)
    for cat in ["food", "transport", "entertainment", "bills", "other"]:
        if cat not in breakdown:
            breakdown[cat] = 0.0

    return dict(breakdown)


# ── Daily Spending ────────────────────────────────────────────────────────────

def get_daily_spending(transactions: List[Dict]) -> List[Dict]:
    """
    Returns total spent per day, sorted ascending.

    Output: [ { "date": "2025-01-01", "amount": 850.0 }, ... ]
    """
    daily = defaultdict(float)
    for txn in transactions:
        date = txn.get("date")
        if isinstance(date, datetime):
            day_key = date.strftime("%Y-%m-%d")
        elif isinstance(date, str):
            day_key = date[:10]
        else:
            continue
        daily[day_key] += txn.get("amount", 0)

    sorted_days = sorted(daily.items())
    return [{"date": d, "amount": round(a, 2)} for d, a in sorted_days]


# ── Month-End Prediction ──────────────────────────────────────────────────────

def predict_month_end(transactions: List[Dict]) -> Dict[str, float]:
    """
    Predicts total spending by end of current month.

    Logic:
        avg_daily = total_spent_this_month / days_elapsed
        predicted = total_spent + (avg_daily * days_remaining)

    Output:
    {
        "spent_so_far":    4956.0,
        "avg_daily":       413.0,
        "days_elapsed":    12,
        "days_remaining":  19,
        "predicted_total": 12803.0
    }
    """
    today        = datetime.utcnow()
    day_of_month = today.day
    days_in_month = (datetime(today.year, today.month % 12 + 1, 1) - timedelta(days=1)).day \
                    if today.month < 12 else 31
    days_remaining = days_in_month - day_of_month

    # Filter to this month only
    this_month_txns = [
        t for t in transactions
        if isinstance(t.get("date"), datetime)
        and t["date"].month == today.month
        and t["date"].year == today.year
    ]

    spent_so_far = sum(t.get("amount", 0) for t in this_month_txns)
    avg_daily    = spent_so_far / max(day_of_month, 1)
    predicted    = spent_so_far + (avg_daily * days_remaining)

    return {
        "spent_so_far":    round(spent_so_far, 2),
        "avg_daily":       round(avg_daily, 2),
        "days_elapsed":    day_of_month,
        "days_remaining":  days_remaining,
        "predicted_total": round(predicted, 2),
    }


# ── Subscription Detection ────────────────────────────────────────────────────

def detect_subscriptions(transactions: List[Dict]) -> List[Dict]:
    """
    Detects recurring monthly transactions.

    Logic:
        Group by merchant.
        If same merchant appears 2+ times with a 25-35 day gap → subscription.

    Output:
    [
        { "merchant": "Netflix", "amount": 649.0, "frequency": "monthly", "occurrences": 3 },
        ...
    ]
    """
    # Group transactions by merchant
    by_merchant = defaultdict(list)
    for txn in transactions:
        merchant = txn.get("merchant", "unknown")
        date     = txn.get("date")
        amount   = txn.get("amount", 0)
        if merchant and isinstance(date, datetime):
            by_merchant[merchant].append({"date": date, "amount": amount})

    subscriptions = []

    for merchant, txns in by_merchant.items():
        if len(txns) < 2:
            continue

        # Sort by date ascending
        sorted_txns = sorted(txns, key=lambda x: x["date"])

        # Check gaps between consecutive occurrences
        gaps = []
        for i in range(1, len(sorted_txns)):
            gap_days = (sorted_txns[i]["date"] - sorted_txns[i-1]["date"]).days
            gaps.append(gap_days)

        # All gaps must be in the 25-35 day range
        if gaps and all(25 <= g <= 35 for g in gaps):
            # Also check amounts are similar (within 5%)
            amounts = [t["amount"] for t in sorted_txns]
            avg_amt = sum(amounts) / len(amounts)
            if all(abs(a - avg_amt) / max(avg_amt, 1) < 0.05 for a in amounts):
                subscriptions.append({
                    "merchant":    merchant,
                    "amount":      round(avg_amt, 2),
                    "frequency":   "monthly",
                    "occurrences": len(sorted_txns),
                })

    return subscriptions


# ── Fraud Detection ───────────────────────────────────────────────────────────

def detect_fraud(transactions: List[Dict], multiplier: float = 3.0) -> List[Dict]:
    """
    Flags transactions that are unusually large compared to the user's average.

    Logic:
        avg = mean of all transaction amounts
        if transaction.amount > avg * multiplier → suspicious

    Output:
    [
        {
            "merchant": "UnknownStore",
            "amount": 15000.0,
            "category": "other",
            "date": datetime,
            "avg_at_time": 420.0,
            "multiple": 35.7
        },
        ...
    ]
    """
    if not transactions:
        return []

    amounts = [t.get("amount", 0) for t in transactions]
    avg     = sum(amounts) / len(amounts)
    threshold = avg * multiplier

    suspicious = []
    for txn in transactions:
        amount = txn.get("amount", 0)
        if amount > threshold:
            suspicious.append({
                "merchant":    txn.get("merchant", "unknown"),
                "amount":      round(amount, 2),
                "category":    txn.get("category", "other"),
                "date":        txn.get("date"),
                "avg_at_time": round(avg, 2),
                "multiple":    round(amount / max(avg, 1), 1),
            })

    return suspicious


# ── Budget vs Actual ──────────────────────────────────────────────────────────

def get_budget_comparison(transactions: List[Dict], limits: Dict[str, float]) -> List[Dict]:
    """
    Compares actual spending vs budget limits per category.

    Input:
        transactions — list of this month's transactions
        limits       — { "food": 3000.0, "transport": 2000.0, ... }

    Output:
    [
        {
            "category": "food",
            "spent": 3200.0,
            "limit": 3000.0,
            "remaining": -200.0,
            "percent": 106.7,
            "status": "over"      # "ok" | "warning" | "over"
        },
        ...
    ]
    """
    breakdown = get_category_breakdown(transactions)
    result    = []

    for category in ["food", "transport", "entertainment", "bills", "other"]:
        spent     = breakdown.get(category, 0.0)
        limit     = limits.get(category, 0.0)
        remaining = limit - spent
        percent   = (spent / max(limit, 1)) * 100

        if percent >= 100:
            status = "over"
        elif percent >= 80:
            status = "warning"
        else:
            status = "ok"

        result.append({
            "category":  category,
            "spent":     round(spent, 2),
            "limit":     round(limit, 2),
            "remaining": round(remaining, 2),
            "percent":   round(percent, 1),
            "status":    status,
        })

    return result


# ── Summary Stats ─────────────────────────────────────────────────────────────

def get_summary_stats(transactions: List[Dict]) -> Dict[str, float]:
    """
    Quick stats for dashboard metric cards.

    Output:
    {
        "total_spent":   12400.0,
        "avg_per_txn":   413.0,
        "txn_count":     30,
        "largest_txn":   2000.0,
        "smallest_txn":  80.0,
    }
    """
    if not transactions:
        return {
            "total_spent":  0.0,
            "avg_per_txn":  0.0,
            "txn_count":    0,
            "largest_txn":  0.0,
            "smallest_txn": 0.0,
        }

    amounts = [t.get("amount", 0) for t in transactions]
    return {
        "total_spent":  round(sum(amounts), 2),
        "avg_per_txn":  round(sum(amounts) / len(amounts), 2),
        "txn_count":    len(amounts),
        "largest_txn":  round(max(amounts), 2),
        "smallest_txn": round(min(amounts), 2),
    }


# ── Goal Simulation ───────────────────────────────────────────────────────────

def simulate_goal(target_amount: float, current_balance: float,
                  avg_monthly_savings: float) -> Dict:
    """
    Calculates how long it takes to afford something.

    Output:
    {
        "can_afford_now":          False,
        "shortfall":               27000.0,
        "months_needed":           5,
        "target_monthly_savings":  5400.0,
        "faster_option":           "Save Rs.6000/month to reach in 4 months"
    }
    """
    if current_balance >= target_amount:
        return {
            "can_afford_now":         True,
            "shortfall":              0.0,
            "months_needed":          0,
            "target_monthly_savings": 0.0,
            "faster_option":          "You can afford this right now from your balance."
        }

    shortfall = target_amount - current_balance
    months    = shortfall / max(avg_monthly_savings, 1)
    months_ceil = int(months) + (1 if months % 1 > 0 else 0)

    # Suggest a faster option (1 month faster)
    faster_months   = max(months_ceil - 1, 1)
    faster_savings  = shortfall / faster_months

    return {
        "can_afford_now":         False,
        "shortfall":              round(shortfall, 2),
        "months_needed":          months_ceil,
        "target_monthly_savings": round(avg_monthly_savings, 2),
        "faster_option":          f"Save ₹{round(faster_savings):,}/month to reach in {faster_months} month{'s' if faster_months > 1 else ''}."
    }
