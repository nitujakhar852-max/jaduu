import streamlit as st
from auth import authenticate_user
from admin import admin_dashboard
from user import user_dashboard

st.set_page_config(page_title="Online Store", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

st.title("🛒 Online Store")

menu = ["Login", "Admin Login"]
choice = st.sidebar.selectbox("Navigation", menu)

if not st.session_state.logged_in:
    if choice == "Login":
        st.subheader("User Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if authenticate_user(username, password):
                st.session_state.logged_in = True
                st.session_state.role = "user"
                st.session_state.username = username
                st.success("Login successful!")
            else:
                st.error("Invalid credentials")

    elif choice == "Admin Login":
        st.subheader("Admin Login")
        admin_user = st.text_input("Admin Username")
        admin_pass = st.text_input("Admin Password", type="password")

        # For demo purposes; replace with secure storage
        if st.button("Login as Admin"):
            if admin_user == "admin" and admin_pass == "admin123":
                st.session_state.logged_in = True
                st.session_state.role = "admin"
                st.success("Admin login successful!")
            else:
                st.error("Invalid admin credentials")

else:
    if st.session_state.role == "admin":
        admin_dashboard()
    elif st.session_state.role == "user":
        user_dashboard(st.session_state.username)

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.session_state.cart = []
        st.experimental_rerun()
