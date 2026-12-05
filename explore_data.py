
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="SakhiLens Data Explorer", layout="wide")

st.title("🌱 SakhiLens — Electricity Data Explorer")
st.write("Exploring real electricity records from an industrial dataset.")

df = pd.read_csv("Steel_industry_data.csv")
df["date"] = pd.to_datetime(
    df["date"], format="%d/%m/%Y %H:%M"
)

# Summary numbers
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total records", f"{len(df):,}")

with col2:
    st.metric("Average usage (kWh)", f"{df['Usage_kWh'].mean():.2f}")

with col3:
    st.metric("Missing values", f"{df.isnull().sum().sum():,}")

# Electricity usage over time
st.subheader("1. Electricity usage over time")

fig1 = px.line(
    df.head(500),
    x="date",
    y="Usage_kWh",
    title="Electricity usage — first 500 records"
)
st.plotly_chart(fig1, use_container_width=True)

# Average usage by load type
st.subheader("2. Average electricity usage by load type")

load_summary = (
    df.groupby("Load_Type", as_index=False)["Usage_kWh"]
    .mean()
)

fig2 = px.bar(
    load_summary,
    x="Load_Type",
    y="Usage_kWh",
    title="Average usage for each load category",
    labels={"Usage_kWh": "Average usage (kWh)", "Load_Type": "Load category"}
)
st.plotly_chart(fig2, use_container_width=True)

# Load category counts
st.subheader("3. Number of records in each load category")

counts = df["Load_Type"].value_counts().reset_index()
counts.columns = ["Load_Type", "Number_of_records"]

fig3 = px.bar(
    counts,
    x="Load_Type",
    y="Number_of_records",
    title="Records by load category"
)
st.plotly_chart(fig3, use_container_width=True)

st.info(
    "These charts describe recorded industrial electricity data. "
    "They are not predictions, and the dataset is not specifically from women's businesses."
)
