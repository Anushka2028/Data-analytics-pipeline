import sqlite3
import pandas as pd

def calculate_kpis():

    print("Calculating KPIs...")

    conn = sqlite3.connect("database/sales.db")

    df = pd.read_sql("SELECT * FROM sales", conn)

    total_revenue = df["Revenue"].sum()

    revenue_by_product = df.groupby("Product")["Revenue"].sum()

    sales_by_region = df.groupby("Region")["Revenue"].sum()

    print("\n===== KPI REPORT =====")

    print("\nTotal Revenue:", total_revenue)

    print("\nRevenue by Product:")
    print(revenue_by_product)

    print("\nSales by Region:")
    print(sales_by_region)

    conn.close()