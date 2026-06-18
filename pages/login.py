import streamlit as st
from db import get_connection


def login_page():

    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM Users
            WHERE Username = ?
            AND Password = ?
            """,
            username,
            password
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            st.session_state.logged_in = True

            st.success(
                f"Welcome {username}"
            )

            st.rerun()

        else:

            st.error(
                "Invalid Username or Password"
            )