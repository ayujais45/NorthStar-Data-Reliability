
import csv
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "Day_06_Dataset"


def read_csv(filename):
    with (RAW / filename).open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def main():
    runs = read_csv("pipeline_runs.csv")
    logs = read_csv("pipeline_logs.csv")
    quality = read_csv("data_quality_results.csv")

    print("\nNORTHSTAR PIPELINE HEALTH ANALYSIS")
    print("=" * 65)

    # 1. Pipeline status by pipeline name
    print("\n1. PIPELINE STATUS SUMMARY")

    summary = defaultdict(Counter)

    for run in runs:
        summary[run["pipeline_name"]][run["status"]] += 1

    for pipeline, counts in sorted(summary.items()):
        print(f"\n{pipeline}")
        for status in ["SUCCESS", "WARNING", "FAILED"]:
            print(f"  {status}: {counts[status]}")

    # 2. Failed pipeline runs
    print("\n2. FAILED PIPELINE RUNS")

    failed_runs = [
        run for run in runs if run["status"] == "FAILED"
    ]

    for run in failed_runs:
        print(
            f"{run['run_id']} | {run['pipeline_name']} | "
            f"Loaded: {run['loaded_count']}/"
            f"{run['source_count']}"
        )

    # 3. Error codes
    print("\n3. PIPELINE LOG ERROR CODES")

    error_counts = Counter(
        (log["error_code"], log["severity"])
        for log in logs
    )

    for (code, severity), count in sorted(error_counts.items()):
        print(f"{code} | {severity}: {count}")

    # 4. Failed quality checks
    print("\n4. DATA QUALITY FAILURES")

    quality_failures = Counter(
        row["rule_name"]
        for row in quality
        if row["status"] == "FAIL"
    )

    for rule, count in sorted(quality_failures.items()):
        print(f"{rule}: {count} failed checks")

    print("\n" + "=" * 65)
    print("Pipeline health analysis completed.")


if __name__ == "__main__":
    main()
