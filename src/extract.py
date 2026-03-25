import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

def get_finance_data(symbol="IBM"):
    api_key = os.getenv("ALPHA_VANTAGE_KEY")
    url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={api_key}'
    
    print(f"--- Fetching data for {symbol} ---")
    response = requests.get(url)
    data = response.json()
    
    # Error Handling: Check if API returned data or an error message
    if "Time Series (Daily)" not in data:
        print("API Error or Limit Reached:", data.get("Note", "Unknown Error"))
        return None

    # Convert to DataFrame
    df = pd.DataFrame.from_dict(data["Time Series (Daily)"], orient='index')
    
    # Data Cleaning: Fix column names and dates
    df.index.name = 'date'
    df = df.reset_index()
    df.columns = ['date', 'open', 'high', 'low', 'close', 'volume']
    
    return df

if __name__ == "__main__":
    stock_df = get_finance_data("IBM")
    if stock_df is not None:
        print(stock_df.head())
        print("\nSuccess! Data shape:", stock_df.shape)