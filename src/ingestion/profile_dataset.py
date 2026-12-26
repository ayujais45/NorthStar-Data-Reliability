
import csv
import json
from pathlib import Path
from collections import Counter
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "Day_06_Dataset"


def read_csv(filename):
    path = RAW / filename

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        columns = reader.fieldnames or []

    return rows, columns


def inspect_file(filename):
    rows, columns = read_csv(filename)

    print(f"\n{filename}")
    print("-" * 55)
    print("Rows:", len(rows))
    print("Columns:", columns)

    return rows


def main():
    print("\nNORTHSTAR DATASET PROFILE")
    print("=" * 60)

    runs = inspect_file("pipeline_runs.csv")
    tasks = inspect_file("pipeline_tasks.csv")
    quality = inspect_file("data_quality_results.csv")
    logs = inspect_file("pipeline_logs.csv")
    orders = inspect_file("orders_batch.csv")
    payments = inspect_file("payments_batch.csv")
    inventory = inspect_file("inventory_snapshot.csv")

    print("\nPIPELINE RUN SUMMARY")
    print(Counter(row["status"] for row in runs))

    print("\nDATA QUALITY SUMMARY")
    print(Counter(row["status"] for row in quality))

    print("\nORDER DATA CHECKS")
    order_ids = [row["order_id"] for row in orders]
    print("Duplicate order rows:", len(order_ids) - len(set(order_ids)))

    invalid_dates = 0
    late_orders = 0
    watermark = datetime.strptime(
        "2026-12-20 00:00:00", "%Y-%m-%d %H:%M:%S"
    )

    for row in orders:
        try:
            order_date = datetime.strptime(
                row["order_date"], "%Y-%m-%d"
            )
            if order_date < watermark:
                late_orders += 1
        except ValueError:
            invalid_dates += 1

    print("Invalid order dates:", invalid_dates)
    print("Orders before configured watermark:", late_orders)

    print("\nPAYMENT DATA CHECKS")
    payment_ids = [row["payment_id"] for row in payments]
    print(
        "Duplicate payment rows:",
        len(payment_ids) - len(set(payment_ids))
    )

    config_path = RAW / "pipeline_config.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))

    print("\nCONFIGURATION")
    print("Expected thresholds:", config["expected_thresholds"])
    print("Retry limit:", config["retry_limit"])
    print("Watermark:", config["watermark"])

    print("\nMISSING CONFIGURED FILES")
    for filename in config["source_paths"].values():
        if not (RAW / filename).exists():
            print(filename)

    print("\n" + "=" * 60)
    print("Dataset inspection completed.")


if __name__ == "__main__":
    main()
