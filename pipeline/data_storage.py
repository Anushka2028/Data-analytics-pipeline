import sqlite3

def store_data(df):

    print("Storing data in database...")

    conn = sqlite3.connect("database/sales.db")

    df.to_sql("sales", conn, if_exists="replace", index=False)

    conn.close()

    print("Data stored in database successfully")