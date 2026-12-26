
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT / "reports" / "detected_incidents.csv"
OUTPUT_FILE = ROOT / "reports" / "root_cause_diagnosis.csv"


DIAGNOSIS_RULES = {
    "partial_load": {
        "cause": "Target loading stopped before all source records were loaded.",
        "recommendation": (
            "Inspect failed tasks and rejected records. "
            "Resume only after checking batch progress and duplicate risk."
        )
    },
    "duplicate_batch": {
        "cause": (
            "A batch replay after a timeout may have "
            "inserted duplicate order IDs."
        ),
        "recommendation": (
            "Compare batch identifiers and existing order IDs. "
            "Use idempotency checks before replay."
        )
    },
    "payment_mismatch": {
        "cause": (
            "Successful payment totals or counts do not "
            "match paid orders."
        ),
        "recommendation": (
            "Reconcile payment IDs, order IDs, statuses, "
            "and amounts before correcting records."
        )
    },
    "schema_drift": {
        "cause": (
            "An incoming field changed its data type "
            "from the expected schema."
        ),
        "recommendation": (
            "Inspect the source schema and validate "
            "type conversions before loading."
        )
    },
    "late_arriving_data": {
        "cause": (
            "Event dates earlier than the stored "
            "watermark were detected."
        ),
        "recommendation": (
            "Review watermark handling and late-data processing. "
            "Confirm arrival timestamps before replay."
        )
    },
    "quality_threshold_breach": {
        "cause": (
            "Data quality failures exceeded "
            "the configured threshold."
        ),
        "recommendation": (
            "Inspect failed quality rules and isolate "
            "invalid records before loading."
        )
    },
    "retry_exhausted": {
        "cause": "The pipeline reached its configured retry limit.",
        "recommendation": (
            "Inspect the original task failure and source "
            "availability before attempting another retry."
        )
    },
    "timeout": {
        "cause": (
            "A pipeline task exceeded its configured "
            "execution timeout."
        ),
        "recommendation": (
            "Inspect task duration, resource usage, and "
            "source responsiveness before retrying."
        )
    },
    "source_delay": {
        "cause": (
            "Source data arrived later than the expected "
            "processing window."
        ),
        "recommendation": (
            "Check source availability and ingestion timing. "
            "Process delayed records using a controlled recovery window."
        )
    },
}


def main():

    if not INPUT_FILE.exists():
        print("Error: Incident report not found:", INPUT_FILE)
        return

    with INPUT_FILE.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        incidents = list(csv.DictReader(file))

    diagnosis_records = []

    print("\nNORTHSTAR ROOT CAUSE DIAGNOSIS")
    print("=" * 75)

    for incident in incidents:

        incident_type = incident["incident_type"]

        diagnosis = DIAGNOSIS_RULES.get(incident_type)

        if diagnosis is None:
            cause = "No diagnosis rule available."
            recommendation = "Investigate the incident manually."
        else:
            cause = diagnosis["cause"]
            recommendation = diagnosis["recommendation"]

        diagnosis_record = {
            "run_id": incident["run_id"],
            "pipeline": incident["pipeline"],
            "incident_type": incident_type,
            "severity": incident["severity"],
            "probable_root_cause": cause,
            "recommended_action": recommendation,
            "evidence": incident["message"],
            "diagnosis_method": "Deterministic rule-based"
        }

        diagnosis_records.append(diagnosis_record)

        print(f"\nIncident Run: {incident['run_id']}")
        print("Pipeline:", incident["pipeline"])
        print("Incident Type:", incident_type)
        print("Severity:", incident["severity"])
        print("Probable Root Cause:", cause)
        print("Recommended Action:", recommendation)
        print("Evidence:", incident["message"])

    # Export diagnosis results
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "run_id",
        "pipeline",
        "incident_type",
        "severity",
        "probable_root_cause",
        "recommended_action",
        "evidence",
        "diagnosis_method",
    ]

    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(diagnosis_records)

    print("\n" + "=" * 75)
    print("Root cause diagnosis completed.")
    print("Diagnosis report saved to:", OUTPUT_FILE)
    print("Total diagnosis records exported:", len(diagnosis_records))
    print("Execution: Analysis only - no data modified.")


if __name__ == "__main__":
    main()
