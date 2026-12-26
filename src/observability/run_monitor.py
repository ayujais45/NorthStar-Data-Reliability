
import csv
from datetime import datetime
from pathlib import Path

from src.observability.incident_samples import sample_incidents
from src.observability.metrics import calculate_metrics


PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORT_FILE = PROJECT_ROOT / "reports" / "pipeline_run_history.csv"


def record_pipeline_runs():

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    records = []

    for incident in sample_incidents:

        metrics = calculate_metrics(incident)

        run = {
            "run_id": f"RUN-{incident.incident_id}",
            "incident_id": incident.incident_id,
            "pipeline": incident.pipeline,
            "run_time": datetime.now().isoformat(timespec="seconds"),
            "expected_records": metrics["expected_records"],
            "actual_records": metrics["actual_records"],
            "record_variance": metrics["record_variance"],
            "completion_percentage": metrics["completion_percentage"],
            "affected_percentage": metrics["affected_percentage"],
            "health_status": metrics["health_status"]
        }

        records.append(run)

    fieldnames = list(records[0].keys())

    with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print("\nNORTHSTAR PIPELINE RUN MONITOR")
    print("=" * 55)

    for record in records:
        print(
            f"{record['run_id']} | "
            f"{record['pipeline']} | "
            f"{record['health_status']}"
        )

    print("=" * 55)
    print(f"Total pipeline runs recorded: {len(records)}")
    print(f"History saved to: {REPORT_FILE}")


if __name__ == "__main__":
    record_pipeline_runs()
