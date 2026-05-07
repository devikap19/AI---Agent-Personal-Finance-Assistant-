import streamlit as st
from utils.db import get_db
from utils.auth import verify_password, create_token, decode_token

st.set_page_config(page_title="Login | Finance Assistant", page_icon="🔐")

# ── Redirect if already logged in ────────────────────────────────────────────

if st.session_state.get("token"):
    try:
        decode_token(st.session_state["token"])
        st.switch_page("pages/3_Dashboard.py")
    except Exception:
        # Token expired — clear it
        st.session_state.clear()


# ── Page UI ───────────────────────────────────────────────────────────────────

st.title("🔐 Login")
st.write("Welcome back. Enter your credentials to continue.")

with st.form("login_form"):
    email    = st.text_input("Email", placeholder="demo@finance.com")
    password = st.text_input("Password", type="password", placeholder="••••••••")
    submit   = st.form_submit_button("Login", use_container_width=True)

if submit:
    if not email or not password:
        st.error("Please enter both email and password.")
    else:
        try:
            db   = get_db()
            user = db.users.find_one({"email": email.lower().strip()})

            if not user:
                st.error("No account found with that email.")
            elif not verify_password(password, user["password_hash"]):
                st.error("Incorrect password.")
            else:
                # Create JWT and store in session
                token = create_token(str(user["_id"]), user["email"])

                st.session_state["token"]   = token
                st.session_state["user_id"] = str(user["_id"])
                st.session_state["name"]    = user["name"]
                st.session_state["email"]   = user["email"]
                st.session_state["balance"] = user.get("balance", 0.0)
                st.session_state["income"]  = user.get("income", 0.0)
                st.session_state["messages"] = []   # clear chat history on login

                st.success(f"Welcome back, {user['name']}!")
                st.switch_page("pages/3_Dashboard.py")

        except Exception as e:
            st.error(f"Login failed: {e}")

st.divider()
st.write("Don't have an account?")
if st.button("Register here"):
    st.switch_page("pages/2_Register.py")

# ── Demo shortcut ─────────────────────────────────────────────────────────────
with st.expander("🚀 Quick Demo Login"):
    st.write("Use these credentials to explore with pre-loaded demo data:")
    st.code("Email:    demo@finance.com\nPassword: demo1234")
    if st.button("Login as Demo User"):
        try:
            db   = get_db()
            user = db.users.find_one({"email": "demo@finance.com"})
            if user:
                token = create_token(str(user["_id"]), user["email"])
                st.session_state["token"]    = token
                st.session_state["user_id"]  = str(user["_id"])
                st.session_state["name"]     = user["name"]
                st.session_state["email"]    = user["email"]
                st.session_state["balance"]  = user.get("balance", 0.0)
                st.session_state["income"]   = user.get("income", 0.0)
                st.session_state["messages"] = []
                st.switch_page("pages/3_Dashboard.py")
            else:
                st.warning("Demo user not found. Run `python scripts/seed.py` first.")
        except Exception as e:
            st.error(f"Error: {e}")
