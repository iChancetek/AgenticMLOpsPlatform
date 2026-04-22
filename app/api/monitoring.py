from fastapi import APIRouter
from orchestrator.master import orchestrator, Runner

router = APIRouter()

@router.get("/metrics")
def get_system_metrics():
    """
    Returns Agent Observeability metrics (Active agents, Task queues, Health, Failures).
    """
    return {
        "active_agents": ["Data Engineering Agent", "ML Engineer Agent"],
        "task_queue_depth": 3,
        "warnings": ["QA Agent: High latency on test db"],
        "system_health": "Optimal"
    }

@router.post("/retrain")
def trigger_retraining():
    """
    Triggers the MLOps Agent to start the continuous retraining pipeline based on drift alerts.
    """
    Runner.run(
        orchestrator,
        prompt="Data Drift Alert received. Trigger MLOps agent to start retraining pipeline."
    )
    return {"message": "Retraining triggered automatically."}

@router.get("/timeline")
def get_pipeline_timeline():
    return [
        {"step": "Data Ingestion", "status": "Completed"},
        {"step": "Cleaning", "status": "Completed"},
        {"step": "Feature Engineering", "status": "Running"},
        {"step": "Training", "status": "Pending"},
        {"step": "Deployment", "status": "Pending"}
    ]
