
# NorthStar Data Reliability Platform

## Day 06 – Model Hackathon

AI-Powered Autonomous Data Pipeline Recovery & Reliability Platform.

## Project Overview

This project develops an AI-assisted data pipeline reliability platform that detects pipeline incidents, investigates root causes, calculates business impact, recommends safe recovery actions and verifies recovery results.

## Core Modules

- Pipeline Observability
- Incident Detection and Severity
- AI Root-Cause Assistant
- Business Impact Assessment
- Recovery Recommendation Planner
- Recovery Simulation and Verification

## Advanced Requirements

- Dependency-Aware Recovery (A2)
- Human Approval Gate and Audit Trail (A5)
- Recovery Effectiveness Scorecard (A8)

## Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- SQLite

## Project Structure

- data/ – Input data and recovery outputs
- config/ – Pipeline configuration and schema contracts
- src/ – Application modules
- dashboard/ – Streamlit interface
- tests/ – Technical acceptance tests
- reports/ – Incident and verification reports
- documentation/ – Project documentation

## Setup Instructions

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Run the application using `streamlit run dashboard/app.py` once the dashboard is implemented.

## Safety

- Raw input data remains unchanged.
- Recovery simulations use separate local output locations.
- State-changing recovery actions require human approval.
- AI does not execute SQL, shell commands or recovery operations.

## Project Status

Initial project structure prepared. Development in progress.
