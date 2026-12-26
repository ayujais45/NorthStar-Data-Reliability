
from src.observability.incident_samples import sample_incidents
from src.detection.incident_detector import detect_incident


def create_recovery_plan(incident):

    detection = detect_incident(incident)

    recovery_rules = {

        "partial_load": {
            "action": "Replay missing records from the source.",
            "validation": "Compare recovered record count with expected count.",
            "risk": "Possible duplicate records during replay."
        },

        "duplicate_batch": {
            "action": "Identify duplicate batch records and prepare deduplication.",
            "validation": "Verify unique transaction and batch identifiers.",
            "risk": "Incorrect deduplication may remove valid transactions."
        },

        "payment_mismatch": {
            "action": "Reconcile unmatched payment and transaction records.",
            "validation": "Verify payment totals and transaction references.",
            "risk": "Incorrect reconciliation may affect financial records."
        },

        "schema_drift": {
            "action": "Review schema differences and prepare a compatible mapping.",
            "validation": "Validate required columns and data types.",
            "risk": "Incorrect schema mapping may cause data loss."
        },

        "late_arriving_data": {
            "action": "Prepare controlled ingestion of late-arriving records.",
            "validation": "Verify event timestamps and record completeness.",
            "risk": "Late records may overlap with already processed data."
        },

        "quality_threshold_breach": {
            "action": "Quarantine invalid records and investigate quality failures.",
            "validation": "Re-run quality checks on the corrected dataset.",
            "risk": "Incorrect filtering may discard valid records."
        }
    }

    rule = recovery_rules.get(incident.incident_type)

    if not detection["detected"]:
        return {
            "incident_id": incident.incident_id,
            "recovery_required": False,
            "message": "No recovery action required."
        }

    if rule is None:
        return {
            "incident_id": incident.incident_id,
            "recovery_required": True,
            "action": "Manual investigation required.",
            "validation": "Manual validation required.",
            "risk": "Unknown recovery risk."
        }

    return {
        "incident_id": incident.incident_id,
        "severity": detection["severity"],
        "recovery_required": True,
        "recommended_action": rule["action"],
        "validation_step": rule["validation"],
        "recovery_risk": rule["risk"],
        "approval_required": True,
        "execution_status": "Not Executed - Awaiting Approval"
    }


if __name__ == "__main__":

    print("\nNORTHSTAR SAFE RECOVERY PLANNER")
    print("=" * 75)

    for incident in sample_incidents:

        plan = create_recovery_plan(incident)

        print(f"\nIncident: {plan['incident_id']}")

        if plan["recovery_required"]:
            print(f"Severity: {plan['severity']}")
            print(f"Recommended Action: {plan['recommended_action']}")
            print(f"Validation: {plan['validation_step']}")
            print(f"Risk: {plan['recovery_risk']}")
            print(f"Approval Required: {plan['approval_required']}")
            print(f"Status: {plan['execution_status']}")
        else:
            print(plan["message"])

    print("\n" + "=" * 75)
    print("Recovery plans generated successfully!")
