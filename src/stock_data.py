import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv


# Load API key from .env
load_dotenv()

api_key = os.getenv("ALPHA_VANTAGE_API_KEY")


# Get stock data from Alpha Vantage
def get_stock_data(symbol, api_key):

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": api_key
    }

    response = requests.get(url, params=params)

    data = response.json()

    return data


# Convert API data to DataFrame
def create_dataframe(time_series):

    df = pd.DataFrame.from_dict(
        time_series,
        orient="index"
    )

    df.columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    df["Open"] = pd.to_numeric(df["Open"])
    df["High"] = pd.to_numeric(df["High"])
    df["Low"] = pd.to_numeric(df["Low"])
    df["Close"] = pd.to_numeric(df["Close"])
    df["Volume"] = pd.to_numeric(df["Volume"])

    df = df.sort_index()

    return df


# Calculate stock statistics
def calculate_statistics(df):

    average_close = df["Close"].mean()
    highest_close = df["Close"].max()
    lowest_close = df["Close"].min()

    return average_close, highest_close, lowest_close


# Create stock chart
def create_chart(df, symbol):

    df["MA_20"] = df["Close"].rolling(window=20).mean()

    plt.figure(figsize=(10, 5))

    plt.plot(
        df.index,
        df["Close"],
        label="Close"
    )

    plt.plot(
        df.index,
        df["MA_20"],
        label="20-Day Moving Average"
    )

    plt.title(f"{symbol} Stock Price")
    plt.xlabel("Date")
    plt.ylabel("Price ($)")

    plt.legend()
    plt.grid(True)

    plt.xticks(
        df.index[::10],
        rotation=45
    )

    plt.tight_layout()

    plt.show()


# Ask user for a valid stock symbol
while True:

    symbol = input("Enter stock symbol: ").upper()

    data = get_stock_data(symbol, api_key)

    if "Time Series (Daily)" not in data:

        print("\nInvalid stock symbol or API error.")
        print("Please try again.\n")

    else:

        time_series = data["Time Series (Daily)"]

        break


# Create DataFrame
df = create_dataframe(time_series)


# Calculate statistics
average_close, highest_close, lowest_close = calculate_statistics(df)


# Display statistics
print("\n===== STOCK STATISTICS =====")
print(f"Average close: {average_close:.2f}")
print(f"Highest close: {highest_close:.2f}")
print(f"Lowest close: {lowest_close:.2f}")


# Create chart
create_chart(df, symbol)