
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


def classify_incident(message):
    message = message.lower()

    rules = [
        ("duplicate_batch", ["duplicate order", "batch replay"]),
        ("partial_load", ["partial batch", "of 500 rows"]),
        ("payment_mismatch", ["payment count", "do not reconcile"]),
        ("schema_drift", ["changed type", "schema drift"]),
        ("late_arriving_data", ["event dates earlier", "watermark"]),
        ("quality_threshold_breach", ["quality failures", "invalid dates"]),
        ("retry_exhausted", ["retry limit reached"]),
        ("timeout", ["exceeded configured timeout"]),
        ("source_delay", ["source data arrived later"]),
    ]

    for incident_type, keywords in rules:
        if any(keyword in message for keyword in keywords):
            return incident_type

    return "unclassified"


def determine_severity(run_status, log_severity):
    if run_status == "FAILED" and log_severity == "ERROR":
        return "Critical"

    if run_status == "FAILED" or log_severity == "ERROR":
        return "High"

    return "Medium"


def main():
    logs = read_csv("pipeline_logs.csv")
    runs = read_csv("pipeline_runs.csv")

    run_lookup = {
        run["run_id"]: run for run in runs
    }

    incidents = []

    for log in logs:
        run = run_lookup.get(log["run_id"], {})

        incident_type = classify_incident(log["message"])

        severity = determine_severity(
            run.get("status", ""),
            log["severity"]
        )

        incidents.append({
            "run_id": log["run_id"],
            "pipeline": run.get("pipeline_name", "Unknown"),
            "original_error_code": log["error_code"],
            "incident_type": incident_type,
            "severity": severity,
            "run_status": run.get("status", "Unknown"),
            "message": log["message"],
        })

    counts = Counter(
        item["incident_type"] for item in incidents
    )

    grouped = defaultdict(list)

    for incident in incidents:
        grouped[incident["incident_type"]].append(incident)

    print("\nNORTHSTAR DATASET INCIDENT DETECTION")
    print("=" * 75)
    print("Total log entries analyzed:", len(incidents))
    print("Detected categories:", len(counts))

    print("\n1. INCIDENT CATEGORY SUMMARY")
    print("-" * 75)

    for incident_type, count in sorted(counts.items()):
        print(f"{incident_type}: {count}")

    print("\n2. DETECTED INCIDENT DETAILS")
    print("-" * 75)

    for incident_type, entries in sorted(grouped.items()):
        print(f"\nINCIDENT TYPE: {incident_type}")
        print("Occurrences:", len(entries))

        for item in entries:
            print(
                f"{item['run_id']} | "
                f"{item['pipeline']} | "
                f"{item['severity']} | "
                f"Original code: {item['original_error_code']}"
            )
            print("Message:", item["message"])

        # Save detected incidents for other project modules
    report_dir = ROOT / "reports"
    report_dir.mkdir(exist_ok=True)

    output_file = report_dir / "detected_incidents.csv"

    fieldnames = [
        "run_id",
        "pipeline",
        "original_error_code",
        "incident_type",
        "severity",
        "run_status",
        "message",
    ]

    with output_file.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(incidents)

    print("\n" + "=" * 75)
    print("Dataset-backed incident detection completed.")
    print("Incident report saved to:", output_file)
    print("Total incidents exported:", len(incidents))
    


if __name__ == "__main__":
    main()
