import streamlit as st
import pandas as pd
import sqlite3

st.title("Sales Analytics Dashboard")

conn = sqlite3.connect("database/sales.db")

df = pd.read_sql("SELECT * FROM sales", conn)

total_revenue = df["Revenue"].sum()

st.metric("Total Revenue", total_revenue)

st.subheader("Revenue by Product")

product_revenue = df.groupby("Product")["Revenue"].sum()

st.bar_chart(product_revenue)

st.subheader("Sales by Region")

region_sales = df.groupby("Region")["Revenue"].sum()

st.bar_chart(region_sales)

st.subheader("Sales Trend")

sales_trend = df.groupby("Date")["Revenue"].sum()

st.line_chart(sales_trend)

conn.close()