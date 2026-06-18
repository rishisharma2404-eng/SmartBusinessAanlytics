import streamlit as st

def detect_column(df, keywords, title):

    for col in df.columns:
        if any(word in col.lower() for word in keywords):
            return col

    st.warning(f"{title} column not detected.")
    return st.selectbox(
        f"Select {title} Column",
        df.columns
    )


def detect_columns(df):

    sales_col = detect_column(
        df,
        ["sales", "revenue", "amount", "income"],
        "Sales"
    )

    quantity_col = detect_column(
        df,
        ["quantity", "qty", "units"],
        "Quantity"
    )

    product_col = detect_column(
        df,
        ["product", "item", "name"],
        "Product"
    )

    return sales_col, quantity_col, product_col