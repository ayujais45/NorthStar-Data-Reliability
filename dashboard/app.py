
import streamlit as st
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"

st.set_page_config(
    page_title="NorthStar Data Reliability",
    page_icon="📊",
    layout="wide"
)

st.title("NorthStar Retail Analytics")
st.subheader("AI-Powered Autonomous Data Pipeline Recovery & Reliability Platform")
st.caption("Incident monitoring | Root-cause analysis | Recovery planning | Audit")

REPORT_FILES = {
    "Pipeline Health": "pipeline_run_history.csv",
    "Detected Incidents": "detected_incidents.csv",
    "Root Cause Diagnosis": "root_cause_diagnosis.csv",
    "Business Impact": "business_impact_report.csv",
    "Recovery Plans": "recovery_plan.csv",
    "Recovery Simulation": "recovery_simulation_report.csv",
    "Dependency Recovery": "dependency_recovery_plan.csv",
    "Approval Audit": "approval_audit_log.csv",
    "Effectiveness Scorecard": "recovery_effectiveness_scorecard.csv",
}


@st.cache_data
def load_report(filename):
    path = REPORTS / filename

    if not path.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()


reports = {
    name: load_report(filename)
    for name, filename in REPORT_FILES.items()
}

incidents = reports["Detected Incidents"]
simulations = reports["Recovery Simulation"]
scorecard = reports["Effectiveness Scorecard"]
approvals = reports["Approval Audit"]

# Main metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Detected Log Events",
    len(incidents)
)

col2.metric(
    "Simulated Events",
    len(simulations)
)

if not simulations.empty and "verification_status" in simulations.columns:
    passed = (
        simulations["verification_status"]
        .astype(str).str.lower() == "passed"
    ).sum()

    verification_rate = round(
        passed / len(simulations) * 100, 2
    )
else:
    verification_rate = 0

col3.metric(
    "Simulation Verification",
    f"{verification_rate}%"
)

if not scorecard.empty and "recovery_effectiveness_score" in scorecard.columns:
    overall_score = round(
        pd.to_numeric(
            scorecard["recovery_effectiveness_score"],
            errors="coerce"
        ).mean(),
        2
    )
else:
    overall_score = 0

col4.metric(
    "Average Effectiveness Score",
    f"{overall_score}/100"
)

st.divider()

st.subheader("Project Reports")

selected_report = st.selectbox(
    "Select a report to view",
    list(REPORT_FILES.keys())
)

selected_data = reports[selected_report]

if selected_data.empty:
    st.warning(
        f"No data available for {selected_report}. "
        "Run the corresponding project script first."
    )
else:
    st.success(
        f"{selected_report}: {len(selected_data)} records"
    )

    st.dataframe(
        selected_data,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download CSV",
        data=selected_data.to_csv(index=False).encode("utf-8"),
        file_name=REPORT_FILES[selected_report],
        mime="text/csv"
    )

st.divider()

st.subheader("Incident Overview")

if not incidents.empty:
    if "severity" in incidents.columns:
        st.write("Incidents by severity")
        st.bar_chart(
            incidents["severity"].value_counts()
        )

    if "incident_type" in incidents.columns:
        st.write("Incidents by type")
        st.bar_chart(
            incidents["incident_type"].value_counts()
        )
else:
    st.info("Run the incident detection module to view incident statistics.")

st.divider()

st.subheader("Recovery Safety Status")

if not simulations.empty:
    st.write("Simulation verification and rollback results")

    status_columns = [
        col for col in [
            "pipeline",
            "verification_status",
            "rollback_status"
        ]
        if col in simulations.columns
    ]

    if status_columns:
        st.dataframe(
            simulations[status_columns],
            use_container_width=True,
            hide_index=True
        )

if not approvals.empty:
    st.write("Human approval audit")
    st.dataframe(
        approvals,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No approval audit records found.")

st.caption(
    "NorthStar prototype — recovery results are simulation-based. "
    "No real production pipeline data is modified."
)
