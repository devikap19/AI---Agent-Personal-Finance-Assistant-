import streamlit as st
from utils.db import get_db
from utils.auth import hash_password, create_token
from models.schemas import UserInDB

st.set_page_config(page_title="Register | Finance Assistant", page_icon="📝")

# ── Redirect if already logged in ────────────────────────────────────────────

if st.session_state.get("token"):
    st.switch_page("pages/3_Dashboard.py")


# ── Page UI ───────────────────────────────────────────────────────────────────

st.title("📝 Create Account")
st.write("Set up your free account to start tracking your finances.")

with st.form("register_form"):
    name            = st.text_input("Full Name", placeholder="Shubh Sharma")
    email           = st.text_input("Email", placeholder="shubh@example.com")
    income          = st.number_input("Monthly Income (₹)", min_value=0.0, value=50000.0, step=1000.0)
    balance         = st.number_input("Current Balance (₹)", min_value=0.0, value=10000.0, step=500.0)
    password        = st.text_input("Password", type="password", placeholder="Min 6 characters")
    confirm_password = st.text_input("Confirm Password", type="password")
    submit          = st.form_submit_button("Create Account", use_container_width=True)

if submit:
    # ── Validation ─────────────────────────────────────────────────────────
    errors = []

    if not name.strip():
        errors.append("Name is required.")
    if not email.strip() or "@" not in email:
        errors.append("Valid email is required.")
    if len(password) < 6:
        errors.append("Password must be at least 6 characters.")
    if password != confirm_password:
        errors.append("Passwords do not match.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        try:
            db = get_db()

            # Check if email already exists
            existing = db.users.find_one({"email": email.lower().strip()})
            if existing:
                st.error("An account with this email already exists.")
            else:
                # Build user document
                user_doc = UserInDB(
                    name          = name.strip(),
                    email         = email.lower().strip(),
                    password_hash = hash_password(password),
                    income        = income,
                    balance       = balance
                ).model_dump()

                result  = db.users.insert_one(user_doc)
                user_id = str(result.inserted_id)

                # Create default budget for current month
                from datetime import datetime
                current_month = datetime.utcnow().strftime("%Y-%m")
                db.budgets.insert_one({
                    "user_id": user_id,
                    "month": current_month,
                    "limits": {
                        "food": 3000.0,
                        "transport": 2000.0,
                        "entertainment": 1500.0,
                        "bills": 2000.0,
                        "other": 1000.0
                    }
                })

                # Auto-login after registration
                token = create_token(user_id, email.lower().strip())
                st.session_state["token"]    = token
                st.session_state["user_id"]  = user_id
                st.session_state["name"]     = name.strip()
                st.session_state["email"]    = email.lower().strip()
                st.session_state["balance"]  = balance
                st.session_state["income"]   = income
                st.session_state["messages"] = []

                st.success(f"Account created! Welcome, {name.strip()}!")
                st.switch_page("pages/3_Dashboard.py")

        except Exception as e:
            st.error(f"Registration failed: {e}")

st.divider()
st.write("Already have an account?")
if st.button("Login here"):
    st.switch_page("pages/1_Login.py")
