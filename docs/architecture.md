# Observable Agentic MLOps Platform Architecture

## Overview
This platform automates the ML lifecycle by orchestrating specialized agents (Data Engineering, ML, QA, DevOps) using the **OpenAI Agents SDK** and **A2A Protocol** over Google Cloud Pub/Sub.

## Agent Hierarchy
1. **Master Orchestrator Agent**: Roots tasks and suspends state pending Human-in-The-Loop approvals.
2. **Data Agent**: Ingestion, Drift detection.
3. **ML Agent**: Hyperparameter autotuning, Serialization.

## Technologies
- **Backend:** FastAPI, PostgreSQL, Google Cloud Pub/Sub, MLFlow.
- **Frontend:** Next.js, app-router, TailwindCSS, Glassmorphism design.
- **CI/CD:** Docker, GitHub Actions, Cloud Build, Google Cloud Run.
