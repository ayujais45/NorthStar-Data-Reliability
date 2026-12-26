
from src.observability.incident_samples import sample_incidents
from src.detection.incident_detector import detect_incident


def calculate_business_impact(incident):

    detection = detect_incident(incident)

    expected = incident.expected_records
    affected = incident.affected_records

    affected_percentage = (affected / expected) * 100

    severity = detection["severity"]

    if severity == "Critical":
        priority = "Immediate Attention"
    elif severity == "High":
        priority = "High Priority"
    elif severity == "Medium":
        priority = "Medium Priority"
    else:
        priority = "Low Priority"

    impact_descriptions = {
        "partial_load": "Incomplete sales or business data may affect reporting and decisions.",
        "duplicate_batch": "Duplicate transactions may cause inaccurate totals and reporting.",
        "payment_mismatch": "Unreconciled payments may affect financial accuracy.",
        "schema_drift": "Unexpected schema changes may interrupt downstream processing.",
        "late_arriving_data": "Delayed records may cause incomplete or outdated reports.",
        "quality_threshold_breach": "Incorrect records may reduce the reliability of business analytics."
    }

    return {
        "incident_id": incident.incident_id,
        "pipeline": incident.pipeline,
        "incident_type": incident.incident_type,
        "severity": severity,
        "affected_records": affected,
        "affected_percentage": round(affected_percentage, 2),
        "business_priority": priority,
        "business_impact": impact_descriptions.get(
            incident.incident_type,
            "Business impact requires investigation."
        ),
        "financial_impact": "Not calculated - financial data required."
    }


if __name__ == "__main__":

    print("\nNORTHSTAR BUSINESS IMPACT ANALYSIS")
    print("=" * 75)

    for incident in sample_incidents:

        result = calculate_business_impact(incident)

        print(f"\nIncident: {result['incident_id']}")
        print(f"Pipeline: {result['pipeline']}")
        print(f"Severity: {result['severity']}")
        print(f"Affected Records: {result['affected_records']}")
        print(f"Affected Percentage: {result['affected_percentage']}%")
        print(f"Business Priority: {result['business_priority']}")
        print(f"Business Impact: {result['business_impact']}")
        print(f"Financial Impact: {result['financial_impact']}")

    print("\n" + "=" * 75)
    print("Business impact analysis completed!")
