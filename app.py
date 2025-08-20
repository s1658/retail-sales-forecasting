import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from io import StringIO

st.set_page_config(page_title="Retail Sales Forecasting", layout="wide")

st.title("📈 Retail Sales Forecasting Dashboard")

@st.cache_data
def load_data(file):
    df = pd.read_csv(file, parse_dates=["Date"])
    # Basic cleaning
    df = df.dropna(subset=["Weekly_Sales"])
    df = df.sort_values("Date")
    return df

st.sidebar.header("Data")
uploaded = st.sidebar.file_uploader("Upload CSV (optional)", type=["csv"])

if uploaded is not None:
    df = load_data(uploaded)
else:
    st.sidebar.info("Using bundled dataset: data/retail_sales_50k.csv")
    df = load_data("data/retail_sales_50k.csv")

# Sidebar filters
st.sidebar.header("Filters")
min_date, max_date = df["Date"].min(), df["Date"].max()
date_range = st.sidebar.date_input("Date range", (min_date, max_date), min_value=min_date, max_value=max_date)

regions = ["All"] + sorted(df["Region"].dropna().unique().tolist())
stores = ["All"] + sorted(df["Store"].dropna().unique().tolist())
categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())

region = st.sidebar.selectbox("Region", regions, index=0)
store = st.sidebar.selectbox("Store", stores, index=0)
category = st.sidebar.selectbox("Category", categories, index=0)

mask = (df["Date"] >= pd.to_datetime(date_range[0])) & (df["Date"] <= pd.to_datetime(date_range[1]))
if region != "All":
    mask &= df["Region"] == region
if store != "All":
    mask &= df["Store"] == store
if category != "All":
    mask &= df["Category"] == category

fdf = df.loc[mask].copy()

# KPIs
col1, col2, col3, col4 = st.columns(4)
total_sales = fdf["Weekly_Sales"].sum()
avg_basket = (fdf["Weekly_Sales"] / fdf["Customers"]).replace([np.inf, -np.inf], np.nan).dropna().mean()
promo_lift = fdf.groupby("Promotions")["Weekly_Sales"].mean()
lift = 100.0 * (promo_lift.get(1, np.nan) - promo_lift.get(0, np.nan)) / (promo_lift.get(0, np.nan) if promo_lift.get(0, np.nan) else np.nan)
unique_customers = fdf["Customers"].sum()

col1.metric("Total Sales", f"{total_sales:,.0f}")
col2.metric("Avg Sales per Customer", f"{avg_basket:,.2f}" if not np.isnan(avg_basket) else "—")
col3.metric("Promo Sales Lift", f"{lift:,.1f}%" if lift==lift else "—")
col4.metric("Customers (sum)", f"{unique_customers:,.0f}")

# Sales over time
st.subheader("Sales Over Time")
daily = fdf.groupby("Date")["Weekly_Sales"].sum().reset_index()
fig1, ax1 = plt.subplots()
ax1.plot(daily["Date"], daily["Weekly_Sales"])
ax1.set_xlabel("Date"); ax1.set_ylabel("Total Weekly Sales")
st.pyplot(fig1)

# Sales by Region
st.subheader("Sales by Region")
region_sales = fdf.groupby("Region")["Weekly_Sales"].sum().sort_values(ascending=False)
st.bar_chart(region_sales)

# Top Stores
st.subheader("Top Stores by Sales")
top_stores = fdf.groupby("Store")["Weekly_Sales"].sum().sort_values(ascending=False).head(10)
st.bar_chart(top_stores)

# Promotion vs Sales
st.subheader("Promotion Impact")
promo = fdf.groupby("Promotions")["Weekly_Sales"].mean().rename({0:"No Promo",1:"Promo"})
st.bar_chart(promo)

st.caption("Tip: Upload your own CSV with the same columns to compare results.")
