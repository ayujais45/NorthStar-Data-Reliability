
from src.observability.incident_samples import sample_incidents


def detect_incident(incident):

    expected = incident.expected_records
    actual = incident.actual_records
    affected = incident.affected_records

    if expected <= 0:
        raise ValueError("Expected records must be greater than zero.")

    affected_percentage = (affected / expected) * 100
    missing_records = max(expected - actual, 0)
    duplicate_records = max(actual - expected, 0)

    incident_type = incident.incident_type

    severity = "Low"
    reason = "No major issue detected."
    detected = False

    # Rule 1: Partial data load
    if incident_type == "partial_load":
        detected = actual < expected
        severity = (
            "Critical" if missing_records / expected >= 0.25
            else "High" if missing_records / expected >= 0.10
            else "Medium"
        )
        reason = f"{missing_records} expected records are missing."

    # Rule 2: Duplicate batch
    elif incident_type == "duplicate_batch":
        detected = duplicate_records > 0
        severity = (
            "Critical" if duplicate_records / expected >= 0.10
            else "High"
        )
        reason = f"{duplicate_records} possible duplicate records detected."

    # Rule 3: Payment reconciliation
    elif incident_type == "payment_mismatch":
        detected = affected > 0
        severity = (
            "Critical" if affected_percentage >= 2
            else "High" if affected_percentage >= 1
            else "Medium"
        )
        reason = f"{affected} payment records require reconciliation."

    # Rule 4: Schema drift
    elif incident_type == "schema_drift":
        detected = True
        severity = "High"
        reason = "Unexpected schema change detected."

    # Rule 5: Late-arriving data
    elif incident_type == "late_arriving_data":
        detected = affected > 0
        severity = (
            "High" if affected_percentage >= 20
            else "Medium"
        )
        reason = f"{affected} records arrived late."

    # Rule 6: Data quality threshold breach
    elif incident_type == "quality_threshold_breach":
        detected = affected_percentage >= 5
        severity = (
            "Critical" if affected_percentage >= 20
            else "High" if affected_percentage >= 10
            else "Medium"
        )
        reason = f"{affected_percentage:.2f}% of records have quality issues."

    return {
        "incident_id": incident.incident_id,
        "incident_type": incident_type,
        "detected": detected,
        "severity": severity if detected else "None",
        "reason": reason if detected else "No incident detected.",
        "affected_percentage": round(affected_percentage, 2)
    }


if __name__ == "__main__":

    print("\nNORTHSTAR INCIDENT DETECTION")
    print("=" * 70)

    for incident in sample_incidents:

        result = detect_incident(incident)

        print(f"\nIncident: {result['incident_id']}")
        print(f"Type: {result['incident_type']}")
        print(f"Detected: {result['detected']}")
        print(f"Severity: {result['severity']}")
        print(f"Reason: {result['reason']}")

    print("\n" + "=" * 70)
    print("Incident detection completed successfully!")
