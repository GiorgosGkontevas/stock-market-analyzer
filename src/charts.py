from pathlib import Path
from datetime import datetime
import matplotlib.pyplot as plt


def create_chart(df, symbol):

    # Calculate 20-day moving average
    df["MA_20"] = df["Close"].rolling(window=20).mean()

    # Create chart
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

    # Show fewer dates so the x-axis is readable
    plt.xticks(
        df.index[::10],
        rotation=45
    )

    plt.tight_layout()

    # Find the main project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Find/create the images folder
    images_folder = project_folder / "images"

    images_folder.mkdir(exist_ok=True)

    # Create timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")

    # Create filename
    chart_path = images_folder / f"{symbol}_chart_{timestamp}.png"

    # Save chart
    plt.savefig(chart_path)

    print(f"\nChart saved: {chart_path}")

    # Display chart
    plt.show()