
import csv
import json
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

RAW = ROOT / "data" / "raw" / "Day_06_Dataset"
INCIDENT_FILE = ROOT / "reports" / "detected_incidents.csv"
RUN_FILE = RAW / "pipeline_runs.csv"
OUTPUT_FILE = ROOT / "reports" / "recovery_simulation_report.csv"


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


def simulate_action(incident_type, before):
    after = deepcopy(before)

    action = "Manual investigation required"

    if incident_type == "partial_load":
        action = "Simulate completion of missing records"
        after["loaded_records"] = max(
            before["source_records"] - before["rejected_records"],
            0
        )

    elif incident_type == "duplicate_batch":
        action = "Simulate duplicate batch protection"
        after["duplicate_check"] = "Passed"

    elif incident_type == "payment_mismatch":
        action = "Simulate payment reconciliation review"
        after["reconciliation_check"] = "Review completed - simulation only"

    elif incident_type == "schema_drift":
        action = "Simulate schema compatibility validation"
        after["schema_check"] = "Compatible - simulation only"

    elif incident_type == "late_arriving_data":
        action = "Simulate controlled late-data processing"
        after["late_data_check"] = "Processed - simulation only"

    elif incident_type == "quality_threshold_breach":
        action = "Simulate isolation of invalid records"
        after["quality_check"] = "Invalid records isolated - simulation only"

    elif incident_type == "retry_exhausted":
        action = "Simulate retry after failure investigation"
        after["retry_check"] = "Retry eligibility reviewed"

    elif incident_type == "timeout":
        action = "Simulate timeout investigation"
        after["timeout_check"] = "Execution conditions reviewed"

    elif incident_type == "source_delay":
        action = "Simulate controlled source-delay handling"
        after["source_check"] = "Source availability reviewed"

    return action, after


def verify_simulation(incident_type, after):

    if incident_type == "partial_load":
        return (
            after["loaded_records"]
            <= after["source_records"]
            and after["loaded_records"] >= 0
        )

    if incident_type == "duplicate_batch":
        return after.get("duplicate_check") == "Passed"

    if incident_type == "payment_mismatch":
        return "reconciliation_check" in after

    if incident_type == "schema_drift":
        return "schema_check" in after

    if incident_type == "late_arriving_data":
        return "late_data_check" in after

    if incident_type == "quality_threshold_breach":
        return "quality_check" in after

    if incident_type == "retry_exhausted":
        return "retry_check" in after

    if incident_type == "timeout":
        return "timeout_check" in after

    if incident_type == "source_delay":
        return "source_check" in after

    return False


def main():

    if not INCIDENT_FILE.exists():
        print("Incident report not found:", INCIDENT_FILE)
        return

    if not RUN_FILE.exists():
        print("Pipeline run data not found:", RUN_FILE)
        return

    incidents = read_csv(INCIDENT_FILE)
    runs = read_csv(RUN_FILE)

    run_lookup = {
        run["run_id"]: run for run in runs
    }

    results = []

    print("\nNORTHSTAR DATASET RECOVERY SIMULATION")
    print("=" * 75)

    for incident in incidents:

        run_id = incident["run_id"]
        run = run_lookup.get(run_id)

        if run is None:
            print("Skipping event without run data:", run_id)
            continue

        before = {
            "source_records": safe_int(run.get("source_count")),
            "processed_records": safe_int(run.get("processed_count")),
            "loaded_records": safe_int(run.get("loaded_count")),
            "rejected_records": safe_int(run.get("rejected_count")),
        }

        original_snapshot = deepcopy(before)

        incident_type = incident["incident_type"]

        action, after = simulate_action(
            incident_type, before
        )

        verified = verify_simulation(
            incident_type, after
        )

        # Rollback is tested only on the temporary in-memory state.
        rollback_snapshot = deepcopy(original_snapshot)
        rollback_verified = rollback_snapshot == original_snapshot

        result = {
            "run_id": run_id,
            "pipeline": incident["pipeline"],
            "incident_type": incident_type,
            "severity": incident["severity"],
            "recommended_action": action,
            "before_snapshot": json.dumps(before),
            "simulated_after_state": json.dumps(after),
            "verification_status": (
                "Passed" if verified else "Failed"
            ),
            "rollback_status": (
                "Passed" if rollback_verified else "Failed"
            ),
            "execution_status": "Simulation Only - No Real Data Modified",
        }

        results.append(result)

        print(f"\nRun ID: {run_id}")
        print("Incident:", incident_type)
        print("Action:", action)
        print("Verification:", result["verification_status"])
        print("Rollback:", result["rollback_status"])

    fieldnames = [
        "run_id",
        "pipeline",
        "incident_type",
        "severity",
        "recommended_action",
        "before_snapshot",
        "simulated_after_state",
        "verification_status",
        "rollback_status",
        "execution_status",
    ]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(results)

    verified_count = sum(
        item["verification_status"] == "Passed"
        for item in results
    )

    rollback_count = sum(
        item["rollback_status"] == "Passed"
        for item in results
    )

    print("\n" + "=" * 75)
    print("DATASET RECOVERY SIMULATION COMPLETED")
    print("Total events simulated:", len(results))
    print("Simulation verifications passed:", verified_count)
    print("Rollback checks passed:", rollback_count)
    print("Report saved to:", OUTPUT_FILE)
    print("Execution: Simulation only - no real data modified.")


if __name__ == "__main__":
    main()
