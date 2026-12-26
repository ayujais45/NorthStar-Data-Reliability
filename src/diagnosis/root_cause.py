
from src.observability.incident_samples import sample_incidents
from src.detection.incident_detector import detect_incident


def diagnose_incident(incident):

    detection = detect_incident(incident)

    incident_type = incident.incident_type

    diagnosis_rules = {

        "partial_load": {
            "cause": "Incomplete data ingestion or interrupted pipeline execution.",
            "recommendation": "Check source availability, ingestion logs and failed records."
        },

        "duplicate_batch": {
            "cause": "A batch retry may have inserted previously processed records.",
            "recommendation": "Check batch identifiers, retry logs and idempotency controls."
        },

        "payment_mismatch": {
            "cause": "Payment and transaction records may not have reconciled correctly.",
            "recommendation": "Compare transaction IDs, payment totals and reconciliation status."
        },

        "schema_drift": {
            "cause": "The incoming dataset structure differs from the expected schema.",
            "recommendation": "Compare source and target schemas before updating mappings."
        },

        "late_arriving_data": {
            "cause": "Some source records arrived after the pipeline processing window.",
            "recommendation": "Check ingestion timestamps, source delays and late-data handling."
        },

        "quality_threshold_breach": {
            "cause": "A portion of records failed the configured data quality checks.",
            "recommendation": "Inspect rejected records and identify the failing quality rules."
        }
    }

    rule = diagnosis_rules.get(incident_type)

    if not rule:
        return {
            "incident_id": incident.incident_id,
            "diagnosis": "Unknown incident type.",
            "evidence": incident.evidence,
            "recommendation": "Investigate the pipeline logs manually."
        }

    return {
        "incident_id": incident.incident_id,
        "incident_type": incident_type,
        "severity": detection["severity"],
        "diagnosis": rule["cause"],
        "evidence": incident.evidence,
        "recommendation": rule["recommendation"],
        "diagnosis_method": "Deterministic fallback"
    }


if __name__ == "__main__":

    print("\nNORTHSTAR ROOT-CAUSE ASSISTANT")
    print("=" * 70)

    for incident in sample_incidents:

        result = diagnose_incident(incident)

        print(f"\nIncident: {result['incident_id']}")
        print(f"Type: {result['incident_type']}")
        print(f"Severity: {result['severity']}")
        print(f"Likely Cause: {result['diagnosis']}")
        print(f"Evidence: {result['evidence']}")
        print(f"Recommendation: {result['recommendation']}")
        print(f"Method: {result['diagnosis_method']}")

    print("\n" + "=" * 70)
    print("Root-cause diagnosis completed!")
