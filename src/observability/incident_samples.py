import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.incident_model import Incident

sample_incidents = [

    Incident(
        incident_id="INC-001",
        incident_type="partial_load",
        title="Incomplete Sales Data Load",
        pipeline="Sales Pipeline",
        severity="High",
        status="Open",
        description="The sales pipeline loaded fewer records than expected.",
        expected_records=10000,
        actual_records=8500,
        affected_records=1500,
        detected_at="2026-12-26 09:15:00",
        evidence=[
            "Expected records: 10000",
            "Actual records: 8500",
            "1500 records are missing"
        ]
    ),

    Incident(
        incident_id="INC-002",
        incident_type="duplicate_batch",
        title="Duplicate Transaction Batch",
        pipeline="Transaction Pipeline",
        severity="High",
        status="Open",
        description="A retry caused duplicate transaction records.",
        expected_records=5000,
        actual_records=5500,
        affected_records=500,
        detected_at="2026-12-26 09:30:00",
        evidence=[
            "Expected records: 5000",
            "Actual records: 5500",
            "Duplicate batch detected"
        ]
    ),

    Incident(
        incident_id="INC-003",
        incident_type="payment_mismatch",
        title="Payment Reconciliation Mismatch",
        pipeline="Payment Pipeline",
        severity="Critical",
        status="Open",
        description="Payment totals do not match transaction totals.",
        expected_records=8000,
        actual_records=7800,
        affected_records=200,
        detected_at="2026-12-26 09:45:00",
        evidence=[
            "Payment records: 8000",
            "Matched records: 7800",
            "200 records require reconciliation"
        ]
    ),

    Incident(
        incident_id="INC-004",
        incident_type="schema_drift",
        title="Customer Schema Drift",
        pipeline="Customer Pipeline",
        severity="High",
        status="Open",
        description="An unexpected column change was detected.",
        expected_records=6000,
        actual_records=6000,
        affected_records=6000,
        detected_at="2026-12-26 10:00:00",
        evidence=[
            "Expected column: customer_id",
            "Unexpected column: customer_reference",
            "Schema validation failed"
        ]
    ),

    Incident(
        incident_id="INC-005",
        incident_type="late_arriving_data",
        title="Late Arriving Sales Records",
        pipeline="Sales Pipeline",
        severity="Medium",
        status="Open",
        description="Some sales records arrived after the processing window.",
        expected_records=4000,
        actual_records=3600,
        affected_records=400,
        detected_at="2026-12-26 10:15:00",
        evidence=[
            "Expected records: 4000",
            "Records received on time: 3600",
            "400 records arrived late"
        ]
    ),

    Incident(
        incident_id="INC-006",
        incident_type="quality_threshold_breach",
        title="Data Quality Threshold Breach",
        pipeline="Product Pipeline",
        severity="Medium",
        status="Open",
        description="The product dataset failed its quality threshold.",
        expected_records=3000,
        actual_records=3000,
        affected_records=240,
        detected_at="2026-12-26 10:30:00",
        evidence=[
            "Total records: 3000",
            "Records with quality issues: 240",
            "Quality score: 92%"
        ]
    )
]


if __name__ == "__main__":
    print("NORTHSTAR SAMPLE INCIDENTS")
    print("=" * 45)

    for incident in sample_incidents:
        print(
            f"{incident.incident_id} | "
            f"{incident.incident_type} | "
            f"{incident.severity} | "
            f"{incident.status}"
        )

    print("=" * 45)
    print(f"Total incidents: {len(sample_incidents)}")
