import pandas as pd

def clean_data(df):

    print("Cleaning data...")

    df = df.dropna()

    df["Date"] = pd.to_datetime(df["Date"])

    df["Revenue"] = df["Quantity"] * df["Price"]

    print("Data cleaning completed")

    return df