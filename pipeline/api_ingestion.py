import requests
import pandas as pd

def fetch_api_data():

    print("Fetching data from API...")

    url = "https://api.coindesk.com/v1/bpi/currentprice.json"

    response = requests.get(url)

    data = response.json()

    price_usd = data["bpi"]["USD"]["rate_float"]

    df = pd.DataFrame({
        "Asset": ["Bitcoin"],
        "Price_USD": [price_usd]
    })

    print("API data fetched successfully")

    return df