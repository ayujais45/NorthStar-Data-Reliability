
import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "Day_06_Dataset"


def read_csv(filename):
    with (RAW / filename).open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def main():
    logs = read_csv("pipeline_logs.csv")
    runs = read_csv("pipeline_runs.csv")

    run_lookup = {
        run["run_id"]: run for run in runs
    }

    grouped = defaultdict(list)

    for log in logs:
        grouped[log["error_code"]].append(log)

    print("\nNORTHSTAR INCIDENT LOG EVIDENCE")
    print("=" * 75)

    for error_code, entries in sorted(grouped.items()):

        print(f"\nERROR CODE: {error_code}")
        print("-" * 75)
        print("Occurrences:", len(entries))

        for entry in entries:
            run = run_lookup.get(entry["run_id"], {})

            print("Run ID:", entry["run_id"])
            print("Pipeline:", run.get("pipeline_name", "Unknown"))
            print("Run Status:", run.get("status", "Unknown"))
            print("Log Severity:", entry["severity"])
            print("Message:", entry["message"])

    print("\n" + "=" * 75)
    print("Incident evidence inspection completed.")


if __name__ == "__main__":
    main()
