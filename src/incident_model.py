
from dataclasses import dataclass, field, asdict


@dataclass
class Incident:
    incident_id: str
    incident_type: str
    title: str
    pipeline: str
    severity: str
    status: str
    description: str

    expected_records: int = 0
    actual_records: int = 0
    affected_records: int = 0

    business_domain: str = "Retail"
    detected_at: str = ""
    evidence: list[str] = field(default_factory=list)

    def __post_init__(self):
        allowed_severities = ["Critical", "High", "Medium", "Low"]
        allowed_statuses = ["Open", "Investigating", "Recovering", "Resolved"]

        if self.severity not in allowed_severities:
            raise ValueError(f"Invalid severity: {self.severity}")

        if self.status not in allowed_statuses:
            raise ValueError(f"Invalid status: {self.status}")

        if min(
            self.expected_records,
            self.actual_records,
            self.affected_records
        ) < 0:
            raise ValueError("Record counts cannot be negative.")

    def to_dict(self):
        return asdict(self)
