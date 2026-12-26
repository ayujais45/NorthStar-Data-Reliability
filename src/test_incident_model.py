
from incident_model import Incident

incident = Incident(
    incident_id="INC-001",
    incident_type="partial_load",
    title="Incomplete Sales Data Load",
    pipeline="Sales Pipeline",
    severity="High",
    status="Open",
    description="Some sales records were not loaded.",
    expected_records=1000,
    actual_records=850,
    affected_records=150,
    evidence=["Expected 1000 records", "Loaded only 850 records"]
)

print("Incident created successfully!")
print(incident.to_dict())
