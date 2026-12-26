
from copy import deepcopy

from src.observability.incident_samples import sample_incidents
from src.recovery.recovery_planner import create_recovery_plan


def simulate_recovery(incident):

    plan = create_recovery_plan(incident)

    if not plan["recovery_required"]:
        return {
            "incident_id": incident.incident_id,
            "status": "No recovery required"
        }

    # Create a temporary snapshot. Original data remains unchanged.
    before = {
        "expected_records": incident.expected_records,
        "actual_records": incident.actual_records,
        "affected_records": incident.affected_records,
        "schema_compatible": False
    }

    simulated = deepcopy(before)

    # Simulate recovery based on the incident type.
    incident_type = incident.incident_type

    if incident_type == "partial_load":
        simulated["actual_records"] = simulated["expected_records"]

    elif incident_type == "duplicate_batch":
        simulated["actual_records"] = simulated["expected_records"]

    elif incident_type == "payment_mismatch":
        simulated["actual_records"] = simulated["expected_records"]
        simulated["affected_records"] = 0

    elif incident_type == "schema_drift":
        simulated["schema_compatible"] = True

    elif incident_type == "late_arriving_data":
        simulated["actual_records"] = simulated["expected_records"]

    elif incident_type == "quality_threshold_breach":
        simulated["affected_records"] = 0

    else:
        return {
            "incident_id": incident.incident_id,
            "status": "Simulation not supported"
        }

    # Verify the simulated recovery.
    if incident_type == "partial_load":
        verified = (
            simulated["actual_records"]
            == simulated["expected_records"]
        )

    elif incident_type == "duplicate_batch":
        verified = (
            simulated["actual_records"]
            <= simulated["expected_records"]
        )

    elif incident_type == "payment_mismatch":
        verified = (
            simulated["actual_records"]
            == simulated["expected_records"]
            and simulated["affected_records"] == 0
        )

    elif incident_type == "schema_drift":
        verified = simulated["schema_compatible"]

    elif incident_type == "late_arriving_data":
        verified = (
            simulated["actual_records"]
            == simulated["expected_records"]
        )

    else:
        verified = simulated["affected_records"] == 0

    # Demonstrate rollback using the original snapshot.
    simulated = deepcopy(before)

    rollback_verified = simulated == before

    return {
        "incident_id": incident.incident_id,
        "incident_type": incident_type,
        "recovery_simulated": True,
        "verification_status": (
            "Passed" if verified else "Failed"
        ),
        "rollback_status": (
            "Passed" if rollback_verified else "Failed"
        ),
        "before": before,
        "after_simulation": {
            "expected_records": (
                incident.expected_records
                if incident_type != "schema_drift"
                else incident.expected_records
            ),
            "actual_records": (
                incident.expected_records
                if incident_type in [
                    "partial_load",
                    "duplicate_batch",
                    "payment_mismatch",
                    "late_arriving_data"
                ]
                else incident.actual_records
            ),
            "affected_records": (
                0 if incident_type in [
                    "payment_mismatch",
                    "quality_threshold_breach"
                ]
                else incident.affected_records
            ),
            "schema_compatible": (
                True if incident_type == "schema_drift"
                else False
            )
        },
        "execution_status": "Simulation Only - No Real Data Modified"
    }


if __name__ == "__main__":

    print("\nNORTHSTAR RECOVERY SIMULATION")
    print("=" * 75)

    for incident in sample_incidents:

        result = simulate_recovery(incident)

        print(f"\nIncident: {result['incident_id']}")
        print(f"Type: {result['incident_type']}")
        print(f"Recovery Simulated: {result['recovery_simulated']}")
        print(f"Verification: {result['verification_status']}")
        print(f"Rollback: {result['rollback_status']}")
        print(f"Execution: {result['execution_status']}")

    print("\n" + "=" * 75)
    print("Recovery simulation completed!")
