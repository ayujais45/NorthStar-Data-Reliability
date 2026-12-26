
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

RAW = ROOT / "data" / "raw" / "Day_06_Dataset"
INCIDENT_FILE = ROOT / "reports" / "detected_incidents.csv"
OUTPUT_FILE = ROOT / "reports" / "business_impact_report.csv"


BUSINESS_DOMAINS = {
    "orders_pipeline": "Order Management",
    "payments_pipeline": "Payment Processing",
    "inventory_pipeline": "Inventory Management",
    "delivery_pipeline": "Delivery Operations",
}


PRIORITY_RULES = {
    "Critical": "Immediate Attention",
    "High": "High Priority",
    "Medium": "Medium Priority",
    "Low": "Low Priority",
}


def read_csv(filepath):
    with filepath.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def safe_int(value):
    try:
        return int(float(value))
    except (ValueError, TypeError):
        return 0


def calculate_completion(source_count, loaded_count):
    if source_count <= 0:
        return 0.0

    return round(
        min(loaded_count / source_count, 1) * 100, 2
    )


def main():

    if not INCIDENT_FILE.exists():
        print("Incident report not found:", INCIDENT_FILE)
        return

    runs_file = RAW / "pipeline_runs.csv"

    if not runs_file.exists():
        print("Pipeline run data not found:", runs_file)
        return

    incidents = read_csv(INCIDENT_FILE)
    runs = read_csv(runs_file)

    run_lookup = {
        run["run_id"]: run for run in runs
    }

    impact_records = []

    print("\nNORTHSTAR BUSINESS IMPACT ASSESSMENT")
    print("=" * 75)

    for incident in incidents:

        run_id = incident["run_id"]
        run = run_lookup.get(run_id)

        if run is None:
            print("Warning: No pipeline run found for", run_id)
            continue

        source_count = safe_int(run.get("source_count"))
        processed_count = safe_int(run.get("processed_count"))
        rejected_count = safe_int(run.get("rejected_count"))
        loaded_count = safe_int(run.get("loaded_count"))

        unloaded_records = max(
            source_count - loaded_count, 0
        )

        completion_rate = calculate_completion(
            source_count, loaded_count
        )

        severity = incident["severity"]

        priority = PRIORITY_RULES.get(
            severity, "Review Required"
        )

        pipeline = incident["pipeline"]

        business_domain = BUSINESS_DOMAINS.get(
            pipeline, "General Operations"
        )

        record = {
            "run_id": run_id,
            "pipeline": pipeline,
            "business_domain": business_domain,
            "incident_type": incident["incident_type"],
            "severity": severity,
            "business_priority": priority,
            "run_status": run.get("status", "Unknown"),
            "source_records": source_count,
            "processed_records": processed_count,
            "loaded_records": loaded_count,
            "rejected_records": rejected_count,
            "unloaded_records": unloaded_records,
            "completion_rate_percent": completion_rate,
            "financial_impact": (
                "Not calculated - verified financial data unavailable"
            ),
            "evidence": incident["message"],
        }

        impact_records.append(record)

        print(f"\nRun ID: {run_id}")
        print("Pipeline:", pipeline)
        print("Business Domain:", business_domain)
        print("Incident:", incident["incident_type"])
        print("Severity:", severity)
        print("Priority:", priority)
        print("Source Records:", source_count)
        print("Loaded Records:", loaded_count)
        print("Rejected Records:", rejected_count)
        print("Unloaded Records:", unloaded_records)
        print("Completion Rate:", str(completion_rate) + "%")

    # Export business impact report
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "run_id",
        "pipeline",
        "business_domain",
        "incident_type",
        "severity",
        "business_priority",
        "run_status",
        "source_records",
        "processed_records",
        "loaded_records",
        "rejected_records",
        "unloaded_records",
        "completion_rate_percent",
        "financial_impact",
        "evidence",
    ]

    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(impact_records)

    print("\n" + "=" * 75)
    print("BUSINESS IMPACT ASSESSMENT COMPLETED")
    print("Total impact records:", len(impact_records))
    print("Report saved to:", OUTPUT_FILE)
    print("Financial impact: Not calculated.")
    print("Execution: Assessment only - no data modified.")


if __name__ == "__main__":
    main()
