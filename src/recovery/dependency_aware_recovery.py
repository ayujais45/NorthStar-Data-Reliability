
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CONFIG_FILE = ROOT / "config" / "pipeline_dependencies.json"
RUN_FILE = ROOT / "data" / "raw" / "Day_06_Dataset" / "pipeline_runs.csv"
OUTPUT_FILE = ROOT / "reports" / "dependency_recovery_plan.csv"


def read_csv(filepath):
    with filepath.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def load_dependencies():
    with CONFIG_FILE.open(
        "r", encoding="utf-8-sig"
    ) as file:
        config = json.load(file)

    return config["dependencies"]


def validate_dependencies(dependencies):
    for pipeline, upstream in dependencies.items():
        for dependency in upstream:
            if dependency not in dependencies:
                raise ValueError(
                    f"Unknown dependency: {dependency}"
                )

            if dependency == pipeline:
                raise ValueError(
                    f"Pipeline cannot depend on itself: {pipeline}"
                )


def get_recovery_order(dependencies):
    visited = set()
    visiting = set()
    order = []

    def visit(pipeline):
        if pipeline in visiting:
            raise ValueError(
                "Circular dependency detected in pipeline configuration."
            )

        if pipeline in visited:
            return

        visiting.add(pipeline)

        for dependency in dependencies[pipeline]:
            visit(dependency)

        visiting.remove(pipeline)
        visited.add(pipeline)
        order.append(pipeline)

    for pipeline in dependencies:
        visit(pipeline)

    return order


def main():

    if not CONFIG_FILE.exists() or not RUN_FILE.exists():
        print("Error: Configuration or pipeline run data is missing.")
        return

    dependencies = load_dependencies()
    validate_dependencies(dependencies)

    recovery_order = get_recovery_order(dependencies)

    runs = read_csv(RUN_FILE)

    # Identify the latest recorded status of each pipeline.
    latest_runs = {}

    for run in runs:
        pipeline = run["pipeline_name"]

        if pipeline not in latest_runs or run["run_id"] > latest_runs[pipeline]["run_id"]:
            latest_runs[pipeline] = run

    failed_pipelines = {
        pipeline
        for pipeline, run in latest_runs.items()
        if run["status"].upper() == "FAILED"
    }

    blocked_pipelines = set()
    results = []

    print("\nNORTHSTAR DEPENDENCY-AWARE RECOVERY")
    print("=" * 75)

    for pipeline in recovery_order:

        upstream = dependencies[pipeline]

        failed_upstream = [
            dependency
            for dependency in upstream
            if dependency in failed_pipelines
            or dependency in blocked_pipelines
        ]

        if pipeline in failed_pipelines:
            if failed_upstream:
                status = "Blocked - Upstream Failure"
                blocked_pipelines.add(pipeline)
            else:
                status = "Ready for Recovery"
        else:
            status = "No Recovery Required"

        result = {
            "pipeline": pipeline,
            "upstream_dependencies": ", ".join(upstream) or "None",
            "latest_run_status": (
                latest_runs[pipeline]["status"]
                if pipeline in latest_runs
                else "No Run Found"
            ),
            "recovery_order": recovery_order.index(pipeline) + 1,
            "failed_upstream_dependencies": (
                ", ".join(failed_upstream) or "None"
            ),
            "recovery_status": status,
            "execution_mode": "Planning Only",
        }

        results.append(result)

        print(f"\nPipeline: {pipeline}")
        print("Dependencies:", result["upstream_dependencies"])
        print("Latest Status:", result["latest_run_status"])
        print("Recovery Order:", result["recovery_order"])
        print("Recovery Status:", status)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(results[0].keys()) if results else []

    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 75)
    print("DEPENDENCY-AWARE RECOVERY COMPLETED")
    print("Total pipelines:", len(results))
    print("Failed pipelines:", len(failed_pipelines))
    print("Blocked pipelines:", len(blocked_pipelines))
    print("Recovery order:", " -> ".join(recovery_order))
    print("Report saved to:", OUTPUT_FILE)
    print("Execution: Planning only - no pipeline modified.")


if __name__ == "__main__":
    main()
