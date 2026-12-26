
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

INCIDENT_FILE = ROOT / "reports" / "detected_incidents.csv"
DIAGNOSIS_FILE = ROOT / "reports" / "root_cause_diagnosis.csv"
OUTPUT_FILE = ROOT / "reports" / "recovery_plan.csv"


RECOVERY_ACTIONS = {
    "partial_load": (
        "Inspect loaded and rejected records. "
        "Resume only after checking batch progress."
    ),
    "duplicate_batch": (
        "Check existing order IDs and batch identifiers. "
        "Use idempotency checks before replay."
    ),
    "payment_mismatch": (
        "Reconcile payment IDs, order IDs, statuses, "
        "and amounts before correcting records."
    ),
    "schema_drift": (
        "Compare incoming and expected schemas. "
        "Validate type conversions before loading."
    ),
    "late_arriving_data": (
        "Review the watermark and identify late records. "
        "Confirm arrival timestamps before replay."
    ),
    "quality_threshold_breach": (
        "Inspect failed quality rules. "
        "Isolate invalid records before loading."
    ),
    "retry_exhausted": (
        "Inspect the original task failure and source availability. "
        "Retry only after resolving the cause."
    ),
    "timeout": (
        "Review task duration and resource usage. "
        "Check source responsiveness before retrying."
    ),
    "source_delay": (
        "Check source availability and ingestion timing. "
        "Plan a controlled recovery window."
    ),
}


PRIORITY = {
    "Critical": 1,
    "High": 2,
    "Medium": 3,
    "Low": 4,
}


def read_csv(filepath):
    with filepath.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def main():

    if not INCIDENT_FILE.exists():
        print("Incident report not found:", INCIDENT_FILE)
        return

    if not DIAGNOSIS_FILE.exists():
        print("Diagnosis report not found:", DIAGNOSIS_FILE)
        return

    incidents = read_csv(INCIDENT_FILE)
    diagnoses = read_csv(DIAGNOSIS_FILE)

    diagnosis_lookup = {
        item["run_id"] + "|" + item["incident_type"]: item
        for item in diagnoses
    }

    recovery_records = []

    print("\nNORTHSTAR DATASET RECOVERY PLANNER")
    print("=" * 75)

    for incident in incidents:

        run_id = incident["run_id"]
        incident_type = incident["incident_type"]
        severity = incident["severity"]

        diagnosis = diagnosis_lookup.get(
            run_id + "|" + incident_type, {}
        )

        action = RECOVERY_ACTIONS.get(
            incident_type,
            "Investigate the incident manually before recovery."
        )

        priority = PRIORITY.get(severity, 5)

        record = {
            "run_id": run_id,
            "pipeline": incident["pipeline"],
            "incident_type": incident_type,
            "severity": severity,
            "priority_rank": priority,
            "probable_root_cause": diagnosis.get(
                "probable_root_cause", "Not available"
            ),
            "recommended_recovery_action": action,
            "human_approval_required": "Yes",
            "execution_status": "Pending Approval",
            "execution_mode": "Recommendation Only",
        }

        recovery_records.append(record)

        print(f"\nRun ID: {run_id}")
        print("Pipeline:", incident["pipeline"])
        print("Incident:", incident_type)
        print("Severity:", severity)
        print("Priority Rank:", priority)
        print("Recovery Action:", action)
        print("Human Approval Required: Yes")
        print("Execution Status: Pending Approval")

    # Sort by priority: Critical first
    recovery_records.sort(
        key=lambda item: item["priority_rank"]
    )

    fieldnames = [
        "run_id",
        "pipeline",
        "incident_type",
        "severity",
        "priority_rank",
        "probable_root_cause",
        "recommended_recovery_action",
        "human_approval_required",
        "execution_status",
        "execution_mode",
    ]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(recovery_records)

    print("\n" + "=" * 75)
    print("RECOVERY PLANNING COMPLETED")
    print("Total recovery plans:", len(recovery_records))
    print("Report saved to:", OUTPUT_FILE)
    print("Human approval: Required for every action.")
    print("Execution: Recommendation only - no data modified.")


if __name__ == "__main__":
    main()
