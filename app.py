import streamlit as st

from pages.login import login_page
from pages.signup import signup_page
from pages.dashboard import dashboard_page

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.sidebar.title("Navigation")

if st.session_state.logged_in:

    dashboard_page()

else:

    menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Signup"]
    )

    if menu == "Login":
        login_page()

    elif menu == "Signup":
        signup_page()

        with open("assets/style.css") as f:
            st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )