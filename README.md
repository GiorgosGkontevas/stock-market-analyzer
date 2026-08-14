# 📈 Stock Market Analyzer

A Python application that fetches real stock market data from the Alpha Vantage API, analyzes it with Pandas, and generates charts and reports.

## Features

- Fetch real stock market data using API requests
- Support multiple stock symbols
- Handle invalid symbols and API errors
- Convert JSON data to Pandas DataFrames
- Calculate average, highest, and lowest closing prices
- Calculate a 20-day moving average
- Generate stock price charts
- Save charts automatically as PNG files
- Generate text reports
- Modular Python project structure

## Example Chart

![AAPL Chart](images/AAPL_chart_2026-08-14_13-06.png)

## Technologies

- Python
- Requests
- Pandas
- Matplotlib
- Alpha Vantage API
- python-dotenv

## Project Structure

```text
Stock Market Analyzer/
│
├── data/
├── images/
├── reports/
├── src/
│   ├── api.py
│   ├── analysis.py
│   ├── charts.py
│   ├── main.py
│   └── report.py
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the main project folder:

```text
ALPHA_VANTAGE_API_KEY=your_api_key_here
```

## Usage

Run the application:

```bash
python src/main.py
```

Then enter a stock symbol, for example:

```text
AAPL
```

The application will:

- Fetch the stock data
- Calculate statistics
- Calculate a 20-day moving average
- Generate a chart
- Save the chart as a PNG file
- Generate a text report

## Example Output

```text
===== STOCK STATISTICS =====
Average close: 293.53
Highest close: 340.08
Lowest close: 246.63
```