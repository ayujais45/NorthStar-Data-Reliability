# NorthStar – System Architecture

## 1. Architecture Overview

NorthStar is a Python-based data pipeline reliability platform. It processes pipeline metadata, logs and quality results to identify incidents, investigate probable causes, assess business impact and recommend controlled recovery actions.

## 2. Processing Architecture

```mermaid
flowchart TD
    A[Raw Pipeline Data] --> B[Data Ingestion]
    B --> C[Pipeline Observability]
    C --> D[Incident Detection]
    D --> E[Root Cause Diagnosis]
    E --> F[Business Impact Assessment]
    F --> G[Recovery Planning]
    G --> H{Human Approval}
    H -->|Approved| I[Recovery Simulation]
    H -->|Rejected| J[Audit Log]
    I --> K[Verification and Rollback Checks]
    K --> L[Recovery Effectiveness Scorecard]
    J --> M[Streamlit Dashboard]
    L --> M
    D --> M
    E --> M
    F --> M
    G --> M
```

## 3. Main Components

- **Input Data:** Pipeline runs, tasks, logs, orders, payments, inventory and quality results.
- **Observability:** Calculates pipeline metrics and identifies processing inconsistencies.
- **Incident Detection:** Uses deterministic rules to identify incident categories and severity.
- **Root Cause Diagnosis:** Produces evidence-based probable causes and recommended checks.
- **Business Impact:** Summarizes affected records and operational impact.
- **Recovery Planner:** Prepares controlled recovery recommendations.
- **Human Approval:** Records approval and rejection decisions.
- **Recovery Simulation:** Demonstrates recovery and verification using separate or in-memory data.
- **Scorecard:** Summarizes recovery effectiveness metrics.
- **Dashboard:** Presents incidents, reports, plans and audit information.

## 4. Advanced Requirements

- A2: Dependency-aware recovery planning.
- A5: Human approval gate and audit trail.
- A8: Recovery effectiveness scorecard.

## 5. Safety Boundaries

- Original input datasets are preserved.
- Recovery demonstrations do not modify production pipeline data.
- State-changing recovery operations require approval.
- Deterministic calculations are handled by Python.
- Diagnosis recommendations do not directly execute SQL, shell commands or recovery operations.

## 6. Limitations

This project is a hackathon prototype. Some acceptance tests use synthetic scenarios and in-memory recovery simulations. The platform has not been validated as a production recovery system.
