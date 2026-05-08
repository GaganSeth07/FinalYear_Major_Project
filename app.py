import streamlit as st
import pandas as pd
import mysql.connector
import subprocess

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="BI Automation Platform",
    layout="wide"
)

# =====================================================
# TITLE
# =====================================================

st.title("🚀 BI Automation Platform")

# =====================================================
# MYSQL CONNECTION FUNCTION
# =====================================================

def get_connection(database):
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="database",
        database=database
    )

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("📌 Navigation")

if "page" not in st.session_state:
    st.session_state.page = "Home"

if st.sidebar.button("🏠 Home", use_container_width=True):
    st.session_state.page = "Home"

if st.sidebar.button("🏭 Production Upload", use_container_width=True):
    st.session_state.page = "Production Upload"

if st.sidebar.button("💰 Sales Upload", use_container_width=True):
    st.session_state.page = "Sales Upload"

if st.sidebar.button("📊 Production Data", use_container_width=True):
    st.session_state.page = "Production Data"

if st.sidebar.button("📈 Sales Data", use_container_width=True):
    st.session_state.page = "Sales Data"

page = st.session_state.page

# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.header("📈 Intelligent Analytics System")

    st.markdown("""
    Welcome to the **BI Automation Platform**, an integrated analytics solution designed to automate
    data ingestion, centralized storage, and business intelligence reporting.

    The platform enables seamless processing of Production and Sales datasets using Python ETL pipelines,
    MySQL databases, and Power BI dashboards for real-time analytical insights.
    """)

    st.divider()

    col1, col2 = st.columns(2)

    # =================================================
    # PRODUCTION ANALYTICS CARD
    # =================================================

    with col1:

        st.info("""
        ### 🏭 Production Analytics

        - Automated Production ETL Pipeline  
        - Machine Performance Monitoring  
        - OEE & Efficiency Tracking  
        - Downtime & Rejection Analysis  
        - Production KPI Visualization  
        """)

    # =================================================
    # SALES ANALYTICS CARD
    # =================================================

    with col2:

        st.info("""
        ### 💰 Sales Analytics

        - Automated Sales Data Processing  
        - Revenue & Profit Insights  
        - Customer & Zone Analysis  
        - Product-wise Sales Tracking  
        - Business KPI Visualization  
        """)

    st.divider()

    # =================================================
    # POWER BI REPORT LINKS
    # =================================================

    st.subheader("🚀 Power BI Dashboards")

    col1, col2 = st.columns(2)

    # 🔹 Production Dashboard
    with col1:

        st.markdown("### 🏭 Production Dashboard")

        st.link_button(
            "🔗 Open Production Power BI Report",
            "https://app.powerbi.com/groups/me/apps/7548ef85-5a23-486e-a974-de68ded6e909/reports/a74e3994-056e-4653-93b0-6aa4fe58dcf0/967d7ceeeb2dfbb18f32?ctid=59052347-f23c-4949-a70d-c3d6859ffaa9&experience=power-bi",
            use_container_width=True
        )

    # 🔹 Sales Dashboard
    with col2:

        st.markdown("### 💰 Sales Dashboard")

        st.link_button(
            "🔗 Open Sales Power BI Report",
            "https://app.powerbi.com/groups/me/apps/2bb8795c-38b5-40b1-ad7a-eef64d7de029/reports/494734fe-8e5b-459f-9d5d-a8beb40d3eab/62343465b90304f6081b?ctid=59052347-f23c-4949-a70d-c3d6859ffaa9&experience=power-bi",
            use_container_width=True
        )

# =====================================================
# PRODUCTION ETL PAGE
# =====================================================

elif page == "Production Upload":

    st.header("🏭 Production ETL Pipeline")

    st.markdown("""
    Upload and process Production Excel datasets into the centralized MySQL database.

    Existing production records will be automatically cleared before loading new data.
    """)

    st.divider()

    if st.button("🚀 Run Production ETL", use_container_width=True):

        try:

            subprocess.run(
                ["python", "Production/production_etl.py"],
                check=True
            )

            st.success("✅ Production ETL Completed Successfully!")

            st.info("🗑️ Old Production data removed and refreshed successfully!")

        except Exception as e:

            st.error(f"❌ Error: {e}")

# =====================================================
# SALES ETL PAGE
# =====================================================

elif page == "Sales Upload":

    st.header("💰 Sales ETL Pipeline")

    st.markdown("""
    Upload and process Sales Excel datasets into the centralized MySQL database.

    Existing sales records will be automatically cleared before loading new data.
    """)

    st.divider()

    if st.button("🚀 Run Sales ETL", use_container_width=True):

        try:

            subprocess.run(
                ["python", "Sales/sales_etl.py"],
                check=True
            )

            st.success("✅ Sales ETL Completed Successfully!")

            st.info("🗑️ Old Sales data removed and refreshed successfully!")

        except Exception as e:

            st.error(f"❌ Error: {e}")

# =====================================================
# PRODUCTION DATA PAGE
# =====================================================

elif page == "Production Data":

    st.header("📊 Production Database")

    conn = get_connection("production_db")

    df = pd.read_sql(
        "SELECT * FROM production_data",
        conn
    )

    # =================================================
    # KPIs
    # =================================================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Rows",
        len(df)
    )

    col2.metric(
        "Total Quantity",
        int(df["TOTAL QTY"].sum())
    )

    col3.metric(
        "Average OEE %",
        round(df["OEE PERCENT"].mean(), 2)
    )

    st.divider()

    st.dataframe(df, use_container_width=True)

    conn.close()

# =====================================================
# SALES DATA PAGE
# =====================================================

elif page == "Sales Data":

    st.header("📈 Sales Database")

    conn = get_connection("sales_db")

    df = pd.read_sql(
        "SELECT * FROM sales_data",
        conn
    )

    # =================================================
    # KPIs
    # =================================================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Rows",
        len(df)
    )

    col2.metric(
        "Total Billed Quantity",
        int(df["Billed Quantity"].sum())
    )

    col3.metric(
        "Average Profit",
        round(df["Margin per piece (Profit)"].mean(), 2)
    )

    st.divider()

    st.dataframe(df, use_container_width=True)

    conn.close()