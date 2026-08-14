import pandas as pd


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


def calculate_statistics(df):

    average_close = df["Close"].mean()
    highest_close = df["Close"].max()
    lowest_close = df["Close"].min()

    return average_close, highest_close, lowest_close