
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SIMULATION_FILE = ROOT / "reports" / "recovery_simulation_report.csv"
APPROVAL_FILE = ROOT / "reports" / "approval_audit_log.csv"
OUTPUT_FILE = ROOT / "reports" / "recovery_effectiveness_scorecard.csv"


def read_csv(filepath):
    if not filepath.exists():
        return []

    with filepath.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def calculate_rate(success, total):
    if total == 0:
        return 0.0

    return round((success / total) * 100, 2)


def main():

    simulations = read_csv(SIMULATION_FILE)
    approvals = read_csv(APPROVAL_FILE)

    if not simulations:
        print("Recovery simulation report missing or empty.")
        return

    pipeline_stats = defaultdict(
        lambda: {
            "total_events": 0,
            "verification_passed": 0,
            "rollback_passed": 0,
        }
    )

    for item in simulations:

        stats = pipeline_stats[item["pipeline"]]

        stats["total_events"] += 1

        if item["verification_status"] == "Passed":
            stats["verification_passed"] += 1

        if item["rollback_status"] == "Passed":
            stats["rollback_passed"] += 1

    approval_stats = defaultdict(
        lambda: {
            "approved": 0,
            "rejected": 0,
        }
    )

    for item in approvals:

        stats = approval_stats[item["pipeline"]]

        if item["approval_status"] == "Approved":
            stats["approved"] += 1

        elif item["approval_status"] == "Rejected":
            stats["rejected"] += 1

    results = []

    total_events = 0
    total_verified = 0
    total_rollbacks = 0

    print("\nNORTHSTAR RECOVERY EFFECTIVENESS SCORECARD")
    print("=" * 75)

    for pipeline, stats in sorted(pipeline_stats.items()):

        total = stats["total_events"]
        verified = stats["verification_passed"]
        rollbacks = stats["rollback_passed"]

        verification_rate = calculate_rate(
            verified, total
        )

        rollback_rate = calculate_rate(
            rollbacks, total
        )

        effectiveness_score = round(
            (verification_rate + rollback_rate) / 2,
            2
        )

        approved = approval_stats[pipeline]["approved"]
        rejected = approval_stats[pipeline]["rejected"]

        approval_decisions = approved + rejected

        approval_rate = calculate_rate(
            approved, approval_decisions
        )

        record = {
            "pipeline": pipeline,
            "total_simulated_events": total,
            "verification_passed": verified,
            "rollback_passed": rollbacks,
            "verification_success_rate": verification_rate,
            "rollback_success_rate": rollback_rate,
            "recovery_effectiveness_score": effectiveness_score,
            "approval_decisions": approval_decisions,
            "approved_actions": approved,
            "rejected_actions": rejected,
            "approval_rate_percent": approval_rate,
            "assessment_type": "Simulation-Based",
        }

        results.append(record)

        total_events += total
        total_verified += verified
        total_rollbacks += rollbacks

        print(f"\nPipeline: {pipeline}")
        print("Simulated Events:", total)
        print("Verification Success:", str(verification_rate) + "%")
        print("Rollback Success:", str(rollback_rate) + "%")
        print("Effectiveness Score:", str(effectiveness_score) + "/100")
        print("Approved Actions:", approved)
        print("Rejected Actions:", rejected)

    overall_verification = calculate_rate(
        total_verified, total_events
    )

    overall_rollback = calculate_rate(
        total_rollbacks, total_events
    )

    overall_score = round(
        (overall_verification + overall_rollback) / 2,
        2
    )

    print("\n" + "=" * 75)
    print("OVERALL RECOVERY EFFECTIVENESS")
    print("Total Simulated Events:", total_events)
    print("Verification Success:", str(overall_verification) + "%")
    print("Rollback Success:", str(overall_rollback) + "%")
    print("Overall Score:", str(overall_score) + "/100")

    OUTPUT_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    fieldnames = list(results[0].keys())

    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nScorecard saved to:", OUTPUT_FILE)
    print("Assessment: Simulation-based, not production recovery.")
    print("No real pipeline data modified.")


if __name__ == "__main__":
    main()
