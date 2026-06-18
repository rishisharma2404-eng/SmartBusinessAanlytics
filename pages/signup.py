import streamlit as st
from db import get_connection


def signup_page():

    st.subheader("Create Account")

    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Sign Up"):

        try:

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO Users
                (Username, Email, Password)

                VALUES (?, ?, ?)
                """,
                username,
                email,
                password
            )

            conn.commit()

            st.success(
                "Account Created Successfully!"
            )

        except Exception as e:

            st.error(str(e))

        finally:

            conn.close()