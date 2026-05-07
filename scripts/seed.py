"""
Seed script — run once before demo.
Creates demo user + 90 days of realistic transaction data.

Usage:
    python scripts/seed.py

Demo login after running:
    Email:    demo@finance.com
    Password: demo1234
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pymongo import MongoClient
from datetime import datetime, timedelta
from dotenv import load_dotenv
import random

load_dotenv()

# ── Config ────────────────────────────────────────────────────────────────────

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME   = os.getenv("DB_NAME", "finance_assistant")

# Merchant pools: (merchant_name, min_amount, max_amount)
MERCHANTS = {
    "food": [
        ("Zomato",      150,  800),
        ("Swiggy",      120,  600),
        ("McDonald's",  200,  450),
        ("Local Dhaba",  80,  200),
        ("Starbucks",   200,  500),
        ("Big Bazaar",  300, 1200),
    ],
    "transport": [
        ("Uber",        100,  400),
        ("Ola",          80,  350),
        ("Rapido",       40,  150),
        ("MSRTC Bus",    30,  100),
        ("Petrol Pump", 500, 2000),
    ],
    "entertainment": [
        ("BookMyShow",  300,  800),
        ("Steam",       400, 2000),
        ("PVR Cinemas", 300,  700),
    ],
    "bills": [
        ("Electricity Board", 800, 1800),
        ("Water Board",       200,  400),
    ],
    "other": [
        ("Amazon",     200, 3000),
        ("Flipkart",   300, 5000),
        ("Medical Store", 100, 800),
        ("Stationery",  50,  300),
        ("Gym",        800, 1500),
    ],
}

# Fixed subscriptions (same amount, same merchant, every ~30 days)
SUBSCRIPTIONS = [
    ("Netflix",        649, "entertainment"),
    ("Spotify",        119, "entertainment"),
    ("Jio Recharge",   239, "bills"),
    ("Amazon Prime",   179, "entertainment"),
]

# Fraud transactions (unusually large amounts)
FRAUD_TRANSACTIONS = [
    {"merchant": "UnknownStore",   "amount": 15000, "category": "other",     "days_ago": 5},
    {"merchant": "ForeignSite",    "amount": 12000, "category": "other",     "days_ago": 18},
]


# ── Helpers ───────────────────────────────────────────────────────────────────

def rand_amount(min_val, max_val):
    """Return a random amount rounded to nearest 10."""
    return round(random.uniform(min_val, max_val) / 10) * 10


def make_transaction(user_id, amount, category, merchant, date,
                     input_method="simulated", is_suspicious=False, is_subscription=False, note=""):
    return {
        "user_id":         user_id,
        "amount":          float(amount),
        "category":        category,
        "merchant":        merchant,
        "date":            date,
        "input_method":    input_method,
        "is_suspicious":   is_suspicious,
        "is_subscription": is_subscription,
        "note":            note,
    }


# ── Main Seed Function ────────────────────────────────────────────────────────

def seed():
    if not MONGO_URI:
        print("ERROR: MONGO_URI not set in .env file")
        sys.exit(1)

    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    db     = client[DB_NAME]

    print("=" * 55)
    print("  Finance Assistant — Seed Script")
    print("=" * 55)

    # ── 1. Clear existing demo data ───────────────────────────────────────────
    existing_demo = db.users.find_one({"email": "demo@finance.com"})
    if existing_demo:
        old_id = str(existing_demo["_id"])
        deleted = db.transactions.delete_many({"user_id": old_id})
        db.goals.delete_many({"user_id": old_id})
        db.budgets.delete_many({"user_id": old_id})
        db.users.delete_one({"_id": existing_demo["_id"]})
        print(f"Cleared existing demo user + {deleted.deleted_count} transactions")

    # ── 2. Create demo user ───────────────────────────────────────────────────
    import bcrypt
    password_hash = bcrypt.hashpw(b"demo1234", bcrypt.gensalt()).decode("utf-8")

    user_doc = {
        "name":          "Demo User",
        "email":         "demo@finance.com",
        "password_hash": password_hash,
        "income":        50000.0,
        "balance":       38500.0,
        "created_at":    datetime.utcnow() - timedelta(days=90),
    }
    result  = db.users.insert_one(user_doc)
    user_id = str(result.inserted_id)
    print(f"Created demo user: demo@finance.com (id: {user_id})")

    # ── 3. Generate 90 days of daily transactions ─────────────────────────────
    today        = datetime.utcnow().replace(hour=12, minute=0, second=0, microsecond=0)
    transactions = []

    for day_offset in range(90):
        txn_date       = today - timedelta(days=day_offset)
        num_txns       = random.randint(2, 5)
        categories_today = random.choices(
            list(MERCHANTS.keys()),
            weights=[35, 25, 10, 15, 15],   # food most common
            k=num_txns
        )

        for category in categories_today:
            merchant, min_amt, max_amt = random.choice(MERCHANTS[category])
            amount = rand_amount(min_amt, max_amt)

            # Vary time of day slightly
            txn_time = txn_date.replace(
                hour=random.randint(8, 22),
                minute=random.randint(0, 59)
            )

            transactions.append(make_transaction(
                user_id   = user_id,
                amount    = amount,
                category  = category,
                merchant  = merchant,
                date      = txn_time,
            ))

    print(f"Generated {len(transactions)} daily transactions over 90 days")

    # ── 4. Add subscription transactions (every ~30 days) ────────────────────
    sub_count = 0
    for merchant, amount, category in SUBSCRIPTIONS:
        for month_offset in range(3):
            # Randomise the day slightly (28-32 day gap)
            base_days  = month_offset * 30 + random.randint(-2, 2)
            sub_date   = today - timedelta(days=base_days)
            transactions.append(make_transaction(
                user_id         = user_id,
                amount          = amount,
                category        = category,
                merchant        = merchant,
                date            = sub_date,
                is_subscription = True,
                note            = "Monthly subscription"
            ))
            sub_count += 1

    print(f"Added {sub_count} subscription transactions ({len(SUBSCRIPTIONS)} merchants x 3 months)")

    # ── 5. Add fraud / suspicious transactions ────────────────────────────────
    for fraud in FRAUD_TRANSACTIONS:
        fraud_date = today - timedelta(days=fraud["days_ago"])
        transactions.append(make_transaction(
            user_id      = user_id,
            amount       = fraud["amount"],
            category     = fraud["category"],
            merchant     = fraud["merchant"],
            date         = fraud_date,
            is_suspicious = True,
            note         = f"Auto-flagged: amount exceeds 3x average"
        ))

    print(f"Added {len(FRAUD_TRANSACTIONS)} suspicious transactions for fraud demo")

    # ── 6. Insert all transactions ────────────────────────────────────────────
    db.transactions.insert_many(transactions)
    print(f"Inserted {len(transactions)} total transactions into MongoDB")

    # ── 7. Create default budget ──────────────────────────────────────────────
    current_month = today.strftime("%Y-%m")
    db.budgets.insert_one({
        "user_id": user_id,
        "month":   current_month,
        "limits": {
            "food":          4000.0,
            "transport":     2500.0,
            "entertainment": 2000.0,
            "bills":         3000.0,
            "other":         2000.0,
        },
        "updated_at": datetime.utcnow()
    })
    print(f"Created default budget for {current_month}")

    # ── 8. Create sample goals ────────────────────────────────────────────────
    goals = [
        {
            "user_id":       user_id,
            "title":         "Buy iPhone 15",
            "target_amount": 80000.0,
            "saved_amount":  25000.0,
            "deadline":      today + timedelta(days=180),
            "created_at":    datetime.utcnow()
        },
        {
            "user_id":       user_id,
            "title":         "Emergency Fund",
            "target_amount": 100000.0,
            "saved_amount":  42000.0,
            "deadline":      today + timedelta(days=365),
            "created_at":    datetime.utcnow()
        },
    ]
    db.goals.insert_many(goals)
    print(f"Created {len(goals)} sample goals")

    # ── Summary ───────────────────────────────────────────────────────────────
    print()
    print("=" * 55)
    print("  Seed complete!")
    print("=" * 55)
    print(f"  Email:    demo@finance.com")
    print(f"  Password: demo1234")
    print(f"  Total transactions: {len(transactions)}")
    print(f"  Subscriptions:      {sub_count}")
    print(f"  Fraud alerts:       {len(FRAUD_TRANSACTIONS)}")
    print("=" * 55)

    client.close()


if __name__ == "__main__":
    seed()
