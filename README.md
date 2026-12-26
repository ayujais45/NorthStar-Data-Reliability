# NorthStar Data Reliability Platform

## Day 06 – Model Hackathon

**AI-Powered Autonomous Data Pipeline Recovery & Reliability Platform**

## Project Overview

NorthStar is a data pipeline reliability platform designed to monitor pipeline health, detect incidents, investigate probable root causes, assess business impact, and recommend safe recovery actions.

The platform combines rule-based analysis, recovery simulations, human approval workflows, audit logging, and a Streamlit dashboard to demonstrate a controlled data recovery process.

## Core Modules

- **Pipeline Observability:** Monitors pipeline runs, execution status, and processing metrics.
- **Incident Detection:** Identifies pipeline issues and classifies incidents by severity.
- **Root-Cause Diagnosis:** Analyzes incident evidence and suggests probable causes.
- **Business Impact Assessment:** Evaluates the potential impact of pipeline failures.
- **Recovery Planning:** Recommends suitable recovery operations.
- **Recovery Simulation:** Demonstrates recovery, verification, and rollback checks without modifying original source data.
- **Monitoring Dashboard:** Displays pipeline health, incident reports, recovery results, and analytics.

## Advanced Requirements

| Requirement | Description |
|---|---|
| A2 – Dependency-Aware Recovery | Identifies pipeline dependencies and prepares an ordered recovery plan. |
| A5 – Human Approval Gate | Records approval or rejection decisions with an audit trail. |
| A8 – Recovery Effectiveness Scorecard | Summarizes verification and rollback results using recovery metrics. |

## Technical Acceptance Tests

A consolidated notebook is available at:

`notebooks/NorthStar_Final_Acceptance_Tests.ipynb`

The project includes eight mandatory technical acceptance checks.

| Test | Description | Result |
|---|---|---|
| 1 | Duplicate-Safe Batch Replay | PASS |
| 2 | Partial-Load Recovery | PASS |
| 3 | Schema Drift Detection | PASS |
| 4 | Payment Reconciliation Anomaly Detection | PASS |
| 5 | Late-Arriving Data and Watermark | PASS – Simulation |
| 6 | Before-and-After Recovery Verification | PASS |
| 7 | Deterministic Execution Without AI | PASS |
| 8 | Human Approval and Rejection Gate | PASS – Simulation |

**Acceptance summary: 8/8 checks completed, 0 failed.**

### Acceptance Test Limitations

- Tests 2 and 6 demonstrate recovery using simulated in-memory data.
- Test 3 uses an intentionally modified schema to demonstrate drift detection.
- Test 5 uses synthetic arrival events because `late_arriving_orders.csv` was not included in the supplied dataset.
- Test 8 demonstrates approval and rejection recording without executing real pipeline operations.
- Test 4 identifies payment reconciliation anomalies; it does not establish that all payments reconcile successfully.

These results demonstrate the implemented validation logic and simulated workflows, not production-scale recovery.

## Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- SQLite

## Project Structure

```text
NorthStar-Data-Reliability/
│
├── config/
├── data/
│   ├── raw/
│   ├── staging/
│   ├── recovery/
│   └── synthetic/
│
├── src/
│   ├── observability/
│   ├── detection/
│   ├── diagnosis/
│   ├── impact/
│   ├── recovery/
│   ├── audit/
│   └── incident_model.py
│
├── dashboard/
│   └── app.py
│
├── notebooks/
│   ├── Mandatory_Technical_Acceptance_Tests_(_1_to_8).ipynb
│   └── NorthStar_Final_Acceptance_Tests.ipynb
│
├── reports/
├── screenshots/
├── tests/
├── documentation/
│
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/ayujais45/NorthStar-Data-Reliability.git
cd NorthStar-Data-Reliability
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit dashboard

```bash
python -m streamlit run dashboard/app.py
```

## Safety and Reliability

- Original source datasets are preserved.
- Recovery demonstrations use simulated or separate output data.
- Recovery recommendations require human approval.
- Approval and rejection decisions are recorded in an audit log.
- Simulated verification and rollback checks do not modify original pipeline data.
- No claim of production execution or secure human authentication is made.

## Team Contributions

The project was developed collaboratively as part of the Day 06 Model Hackathon.

- **Jangam Pallavi:** Assigned Missions A–F; implementation completed by Ayushi during Pallavi's unavailability.
- **Ayushi Jaiswal:** Advanced Requirements A2, A5 and A8; project integration, dashboard, documentation, and consolidated acceptance testing.
- **Duttala Navadeep Reddy:** Mandatory Technical Acceptance Tests 1–4 and original acceptance-test notebook contribution.
- **Chalamsetty Nivas Krishna:** Mandatory Technical Acceptance Tests 5–8 and acceptance-test contribution.## Project Status

**Implementation and demonstration completed.**

- Core incident detection, diagnosis, impact assessment, and recovery planning modules implemented.
- Advanced recovery requirements A2, A5 and A8 implemented.
- Streamlit dashboard available.
- Eight mandatory acceptance checks completed and documented.
- Reports, notebooks, and project deliverables pushed to GitHub.

## Repository

[NorthStar Data Reliability – GitHub](https://github.com/ayujais45/NorthStar-Data-Reliability)
