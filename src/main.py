import os
from dotenv import load_dotenv
from report import create_report
from api import get_stock_data
from analysis import create_dataframe, calculate_statistics
from charts import create_chart


def main():

    # Load API key from .env
    load_dotenv()

    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

    while True:

        symbol = input("Enter stock symbol: ").upper()

        data = get_stock_data(symbol, api_key)

        if "Time Series (Daily)" not in data:

            print("\nAPI RESPONSE:")
            print(data)

            print("\nInvalid stock symbol or API error.")
            print("Please try again.\n")

        else:

            time_series = data["Time Series (Daily)"]

            break

        # Convert API data to DataFrame
    df = create_dataframe(time_series)

    # Calculate statistics
    average_close, highest_close, lowest_close = calculate_statistics(df)

    # Display statistics
    print("\n===== STOCK STATISTICS =====")
    print(f"Average close: {average_close:.2f}")
    print(f"Highest close: {highest_close:.2f}")
    print(f"Lowest close: {lowest_close:.2f}")

    # Create report
    create_report(
        symbol,
        average_close,
        highest_close,
        lowest_close
    )

    # Create chart
    create_chart(df, symbol)


if __name__ == "__main__":
    main()