import streamlit as st
from services.persistence.exercise_repository import authenticate_user, register_user


def render_login_wall():
    if st.session_state.get("user_id") is not None:
        return True

    st.markdown(
        """
        <div class="auth-hero">
            <div class="auth-badge">AI-POWERED FITNESS</div>
            <h1 class="auth-title">🏋️‍♂️ Moksha AI GYM Coach</h1>
            <p class="auth-subtitle">
                Real-time pose detection, rep counting, and proactive AI voice coaching.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    login_tab, register_tab = st.tabs(["🔐 Login", "📝 Register (New User)"])

    with login_tab:
        with st.form("login_form", clear_on_submit=False):
            st.markdown("#### Welcome back")
            username = st.text_input("Username", placeholder="e.g. Moksha")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            login_button = st.form_submit_button("Log In", use_container_width=True)

        if login_button:
            user, error = authenticate_user(username, password)
            if error:
                st.error(error)
                return False

            st.session_state["user_id"] = user["id"]
            st.session_state["username"] = user["username"]
            st.rerun()

    with register_tab:
        with st.form("register_form", clear_on_submit=False):
            st.markdown("#### Create a new account")
            new_username = st.text_input("Choose a Username", placeholder="e.g. Moksha")
            new_password = st.text_input(
                "Create Password", type="password", placeholder="Minimum 4 characters"
            )
            confirm_password = st.text_input(
                "Confirm Password", type="password", placeholder="Re-enter your password"
            )
            register_button = st.form_submit_button("Register & Start", use_container_width=True)

        if register_button:
            if new_password != confirm_password:
                st.error("Passwords do not match.")
                return False

            user, error = register_user(new_username, new_password)
            if error:
                st.error(error)
                return False

            st.session_state["user_id"] = user["id"]
            st.session_state["username"] = user["username"]
            st.success(f"Welcome, {user['username']}! Account created.")
            st.rerun()

    return False