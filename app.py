import streamlit as st
from src.data_loader import load_and_clean_data
from src.analytics import calculate_kpis, revenue_by_category, monthly_revenue_trend

# Must be the first Streamlit command
st.set_page_config(page_title="Sales Analytics", layout="wide")
st.title("E-Commerce Sales Dashboard")

# 1. Load data using caching so CSV isn't re-read on every click
@st.cache_data
def get_data():
    return load_and_clean_data("data/sales.csv")

df = get_data()

# 2. Sidebar filters
st.sidebar.header("Filters")
selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=df["region"].unique(),
    default=df["region"].unique()
)

filtered_df = df[df["region"].isin(selected_regions)]

if filtered_df.empty:
    st.warning("Select at least one region to view data.")
    st.stop()

# 3. KPI Row (3 columns side by side)
kpis = calculate_kpis(filtered_df)
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"₹{kpis['total_revenue']:,.0f}")
col2.metric("Total Orders", kpis["total_orders"])
col3.metric("Avg Order Value", f"₹{kpis['aov']:,.0f}")

st.divider()

# 4. Tabs for clean navigation
tab1, tab2 = st.tabs(["Charts & Trends", "Cleaned Data"])

with tab1:
    left, right = st.columns(2)
    with left:
        st.subheader("Revenue by Category")
        cat_df = revenue_by_category(filtered_df)
        st.bar_chart(cat_df, x="category", y="revenue")

    with right:
        st.subheader("Monthly Revenue Trend")
        trend_df = monthly_revenue_trend(filtered_df)
        st.line_chart(trend_df, x="month", y="revenue")

with tab2:
    st.subheader("Filtered Dataset")
    st.dataframe(filtered_df, use_container_width=True)

    # Export button
    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered CSV",
        data=csv_bytes,
        file_name="filtered_sales.csv",
        mime="text/csv"
    )