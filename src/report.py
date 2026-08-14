from pathlib import Path
from datetime import datetime


def create_report(symbol, average_close, highest_close, lowest_close):

    project_folder = Path(__file__).resolve().parent.parent

    reports_folder = project_folder / "reports"

    reports_folder.mkdir(exist_ok=True)

    current_date = datetime.now().strftime("%Y-%m-%d")

    report_path = reports_folder / f"{symbol}_report_{current_date}.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("===== STOCK MARKET REPORT =====\n")
        file.write(f"Stock: {symbol}\n\n")

        file.write(f"Average close: ${average_close:.2f}\n")
        file.write(f"Highest close: ${highest_close:.2f}\n")
        file.write(f"Lowest close: ${lowest_close:.2f}\n")

    print(f"\nReport saved: {report_path}")