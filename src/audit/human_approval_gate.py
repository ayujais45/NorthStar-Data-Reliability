
import csv
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PLAN_FILE = ROOT / "reports" / "recovery_plan.csv"
AUDIT_FILE = ROOT / "reports" / "approval_audit_log.csv"


def read_csv(filepath):
    with filepath.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def main():

    if not PLAN_FILE.exists():
        print("Recovery plan not found:", PLAN_FILE)
        return

    plans = read_csv(PLAN_FILE)

    if not plans:
        print("No recovery plans available.")
        return

    print("\nNORTHSTAR HUMAN APPROVAL GATE")
    print("=" * 65)

    print("Available recovery plans:")

    available_runs = sorted({
        plan["run_id"] for plan in plans
    })

    for run_id in available_runs:
        print("-", run_id)

    selected_run = input(
        "\nEnter the Run ID requiring approval: "
    ).strip().upper()

    selected_plans = [
        plan for plan in plans
        if plan["run_id"].upper() == selected_run
    ]

    if not selected_plans:
        print("Invalid Run ID. No approval recorded.")
        return

    print("\nSelected recovery actions:")

    for plan in selected_plans:
        print("\nIncident:", plan["incident_type"])
        print("Pipeline:", plan["pipeline"])
        print("Severity:", plan["severity"])
        print(
            "Action:",
            plan["recommended_recovery_action"]
        )

    print("\nChoose a decision:")
    print("1. Approve")
    print("2. Reject")

    decision = input("Enter choice (1/2): ").strip()

    if decision not in ["1", "2"]:
        print("Invalid decision. No approval recorded.")
        return

    approval_status = (
        "Approved" if decision == "1" else "Rejected"
    )

    execution_status = (
        "Approved - Awaiting Controlled Execution"
        if decision == "1"
        else "Rejected - Not Executed"
    )

    approver = input(
        "Enter approver name or ID: "
    ).strip()

    if not approver:
        approver = "Project Operator"

    timestamp = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    AUDIT_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    fieldnames = [
        "timestamp",
        "run_id",
        "pipeline",
        "incident_type",
        "approver",
        "approval_status",
        "execution_status",
        "execution_mode",
    ]

    file_exists = AUDIT_FILE.exists()

    with AUDIT_FILE.open(
        "a", encoding="utf-8", newline=""
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )

        if not file_exists or AUDIT_FILE.stat().st_size == 0:
            writer.writeheader()

        for plan in selected_plans:
            writer.writerow({
                "timestamp": timestamp,
                "run_id": plan["run_id"],
                "pipeline": plan["pipeline"],
                "incident_type": plan["incident_type"],
                "approver": approver,
                "approval_status": approval_status,
                "execution_status": execution_status,
                "execution_mode": "Approval Only - No Real Recovery",
            })

    print("\n" + "=" * 65)
    print("HUMAN APPROVAL PROCESS COMPLETED")
    print("Run ID:", selected_run)
    print("Approval:", approval_status)
    print("Actions recorded:", len(selected_plans))
    print("Approver:", approver)
    print("Audit report:", AUDIT_FILE)
    print("Execution:", execution_status)
    print("No real pipeline data was modified.")


if __name__ == "__main__":
    main()
