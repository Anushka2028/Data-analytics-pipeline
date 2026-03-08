import pandas as pd

def load_data():

    print("Loading raw sales data...")

    df = pd.read_csv("data/raw_sales.csv")

    print("Data loaded successfully")

    return df