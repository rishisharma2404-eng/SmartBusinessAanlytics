import streamlit as st
import pandas as pd
import plotly.express as px

from upload import upload_file
from analytics import detect_columns
from save_to_db import save_dataframe


def dashboard_page():

    # =========================
    # LOGOUT BUTTON
    # =========================

    col1, col2 = st.columns([8, 1])

    with col2:
        if st.button("Logout"):

            st.session_state.logged_in = False

            st.rerun()

    # =========================
    # PAGE TITLE
    # =========================

    st.title("📊 Smart Business Analytics Dashboard")

    # =========================
    # FILE UPLOAD
    # =========================

    file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if file is not None:

        # =========================
        # READ FILE
        # =========================

        df = upload_file(file)

        st.subheader("📄 Dataset Preview")

        st.dataframe(df.head())

        # =========================
        # COLUMN DETECTION
        # =========================

        sales_col, quantity_col, product_col = detect_columns(df)

        # =========================
        # CREATE SALES COLUMN
        # =========================

        price_columns = [
            col
            for col in df.columns
            if "price" in col.lower()
        ]

        if quantity_col and len(price_columns) > 0:

            price_col = price_columns[0]

            df["Sales"] = (
                pd.to_numeric(
                    df[price_col],
                    errors="coerce"
                )
                *
                pd.to_numeric(
                    df[quantity_col],
                    errors="coerce"
                )
            )

            sales_col = "Sales"

        # =========================
        # VALIDATION
        # =========================

        if not all([
            sales_col,
            quantity_col,
            product_col
        ]):

            st.error(
                "Unable to identify required columns."
            )

            st.stop()

        # =========================
        # DETECTED COLUMNS
        # =========================

        st.success(
            "✅ Columns Detected Automatically"
        )

        c1, c2, c3 = st.columns(3)

        c1.info(
            f"💰 Sales: {sales_col}"
        )

        c2.info(
            f"📦 Quantity: {quantity_col}"
        )

        c3.info(
            f"🛒 Product: {product_col}"
        )

        # =========================
        # KPI CALCULATIONS
        # =========================

        total_sales = df[sales_col].sum()

        total_quantity = (
            pd.to_numeric(
                df[quantity_col],
                errors="coerce"
            ).sum()
        )

        top_product = (
            df.groupby(product_col)[sales_col]
            .sum()
            .idxmax()
        )

        average_sales = (
            df[sales_col]
            .mean()
        )

        # =========================
        # KPI SECTION
        # =========================

        st.subheader("📈 Business KPIs")

        kpi1, kpi2, kpi3, kpi4 = st.columns(4)

        kpi1.metric(
            "Total Sales",
            f"₹ {total_sales:,.2f}"
        )

        kpi2.metric(
            "Total Quantity",
            f"{total_quantity:,.0f}"
        )

        kpi3.metric(
            "Top Product",
            str(top_product)
        )

        kpi4.metric(
            "Average Sales",
            f"₹ {average_sales:,.2f}"
        )

        # =========================
        # SAVE TO SQL SERVER
        # =========================

        if st.button(
            "💾 Save Data To SQL Server"
        ):

            save_dataframe(df)

            st.success(
                "Data Saved Successfully!"
            )

        # =========================
        # SALES BY PRODUCT
        # =========================

        st.subheader(
            "📊 Sales by Product"
        )

        product_sales = (
            df.groupby(product_col)[sales_col]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            product_sales,
            x=product_col,
            y=sales_col,
            title="Sales by Product",
            text_auto=True
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # =========================
        # PIE CHART
        # =========================

        st.subheader(
            "🥧 Product Contribution"
        )

        pie_fig = px.pie(
            product_sales,
            names=product_col,
            values=sales_col
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

        # =========================
        # SALES TREND
        # =========================

        date_columns = [
            col
            for col in df.columns
            if "date" in col.lower()
        ]

        if len(date_columns) > 0:

            date_col = date_columns[0]

            try:

                df[date_col] = pd.to_datetime(
                    df[date_col],
                    errors="coerce"
                )

                trend_df = (
                    df.groupby(date_col)[sales_col]
                    .sum()
                    .reset_index()
                )

                st.subheader(
                    "📅 Sales Trend"
                )

                trend_chart = px.line(
                    trend_df,
                    x=date_col,
                    y=sales_col,
                    markers=True,
                    title="Sales Trend Over Time"
                )

                st.plotly_chart(
                    trend_chart,
                    use_container_width=True
                )

            except Exception:

                st.warning(
                    "Date column detected but trend chart could not be generated."
                )

    else:

        st.info(
            "⬆️ Upload a CSV file to begin analysis."
        )