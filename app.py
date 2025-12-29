import streamlit as st
import pandas as pd
import plotly.express as px
# Page config
st.set_page_config(
    page_title="Online Course Rating Dashboard",
    layout="wide"
)

# Load data
df = pd.read_csv("online_courses_uses.csv")

# -------------------- SIDEBAR FILTERS --------------------
st.sidebar.title("Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

platform_filter = st.sidebar.multiselect(
    "Select Platform",
    options=df["Platform"].unique(),
    default=df["Platform"].unique()
)

price_range = st.sidebar.slider(
    "Select Price Range ($)",
    min_value=int(df["Price ($)"].min()),
    max_value=int(df["Price ($)"].max()),
    value=(int(df["Price ($)"].min()), int(df["Price ($)"].max()))
)

# Apply filters
filtered_df = df[
    (df["Category"].isin(category_filter)) &
    (df["Platform"].isin(platform_filter)) &
    (df["Price ($)"] >= price_range[0]) &
    (df["Price ($)"] <= price_range[1])
]

# -------------------- TITLE --------------------
st.title("📊 Online Course Rating Analysis Dashboard")
st.markdown("**Minor 1 – Exploratory Data Analysis (EDA)**")

# -------------------- KPI SECTION --------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("⭐ Average Rating", round(filtered_df["Rating (out of 5)"].mean(), 2))
col2.metric("👥 Total Enrolled", int(filtered_df["Enrolled_Students"].sum()))
col3.metric("💰 Avg Price ($)", round(filtered_df["Price ($)"].mean(), 2))
col4.metric("📘 Total Courses", filtered_df["Course_Name"].nunique())

st.divider()

# -------------------- ROW 1 --------------------
col5, col6 = st.columns(2)

with col5:
    fig1 = px.histogram(
        filtered_df,
        x="Rating (out of 5)",
        nbins=20,
        title="Distribution of Course Ratings"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col6:
    fig2 = px.box(
        filtered_df,
        x="Category",
        y="Rating (out of 5)",
        title="Rating Distribution by Category"
    )
    st.plotly_chart(fig2, use_container_width=True)

# -------------------- ROW 2 --------------------
top_courses = filtered_df.sort_values(
    by="Enrolled_Students",
    ascending=False
).head(10)

fig3 = px.bar(
    top_courses,
    y="Course_Name",
    x="Enrolled_Students",
    title="Top 10 Most Enrolled Courses"
)
st.plotly_chart(fig3, use_container_width=True)

# -------------------- ROW 3 --------------------
col7, col8 = st.columns(2)

with col7:
    fig4 = px.scatter(
        filtered_df,
        x="Enrolled_Students",
        y="Rating (out of 5)",
        color="Category",
        title="Rating vs Enrolled Students"
    )
    st.plotly_chart(fig4, use_container_width=True)

with col8:
    fig5 = px.scatter(
        filtered_df,
        x="Price ($)",
        y="Rating (out of 5)",
        title="Price vs Course Rating"
    )
    st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")
st.markdown("**Conclusion:** The dashboard highlights course quality, popularity, pricing trends, and category-wise performance.")
