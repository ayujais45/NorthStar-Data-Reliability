
from src.observability.incident_samples import sample_incidents


def calculate_metrics(incident):

    expected = incident.expected_records
    actual = incident.actual_records
    affected = incident.affected_records

    if expected <= 0:
        raise ValueError("Expected records must be greater than zero.")

    record_variance = actual - expected

    completion_percentage = min(
        (actual / expected) * 100, 100
    )

    affected_percentage = (
        affected / expected
    ) * 100

    quality_score = max(
        0, 100 - affected_percentage
    )

    if affected_percentage >= 10:
        health_status = "Unhealthy"
    elif affected_percentage >= 5:
        health_status = "Degraded"
    else:
        health_status = "Healthy"

    return {
        "incident_id": incident.incident_id,
        "pipeline": incident.pipeline,
        "expected_records": expected,
        "actual_records": actual,
        "record_variance": record_variance,
        "completion_percentage": round(completion_percentage, 2),
        "affected_percentage": round(affected_percentage, 2),
        "quality_score": round(quality_score, 2),
        "health_status": health_status
    }


if __name__ == "__main__":

    print("\nNORTHSTAR PIPELINE OBSERVABILITY")
    print("=" * 75)

    for incident in sample_incidents:

        metrics = calculate_metrics(incident)

        print(
            f"\n{metrics['incident_id']} - "
            f"{metrics['pipeline']}"
        )

        print(f"Expected Records: {metrics['expected_records']}")
        print(f"Actual Records: {metrics['actual_records']}")
        print(f"Record Variance: {metrics['record_variance']}")
        print(f"Completion: {metrics['completion_percentage']}%")
        print(f"Affected: {metrics['affected_percentage']}%")
        print(f"Quality Score: {metrics['quality_score']}%")
        print(f"Pipeline Health: {metrics['health_status']}")

    print("\n" + "=" * 75)
    print("Observability metrics calculated successfully!")
