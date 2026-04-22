from fastapi import APIRouter, BackgroundTasks
from pydantic import BaseModel
from orchestrator.master import orchestrator, Runner

router = APIRouter()

class TrainingRequest(BaseModel):
    dataset_name: str
    target_column: str
    model_types: list[str] = ["RandomForest", "XGBoost"]
    auto_pilot: bool = True

@router.post("/start")
async def start_training(req: TrainingRequest, background_tasks: BackgroundTasks):
    """
    Triggers the ML Engineering Agent to start hyperparameter search, training, and evaluation.
    """
    def run_training_pipeline():
        Runner.run(
            orchestrator, 
            prompt=f"Start ML Pipeline on {req.dataset_name}. Target: {req.target_column}. Auto Pilot: {req.auto_pilot}. Hand off to ML Engineer Agent."
        )

    background_tasks.add_task(run_training_pipeline)
    
    return {"message": "Training pipeline initiated", "workflow_id": "wf_123456"}

@router.get("/status/{workflow_id}")
def get_training_status(workflow_id: str):
    # This would read from Cloud SQL to get real-time progress for the frontend Progress Bars
    return {
        "workflow_id": workflow_id,
        "step": "7 of 15",
        "agent": "ML Engineer Agent",
        "action": "Hyperparameter Optimization",
        "progress": 80,
        "status": "Running",
        "events": [
            "Inspecting schema...",
            "Running model training..."
        ]
    }
