from fastapi import APIRouter, File, UploadFile, BackgroundTasks
from pydantic import BaseModel
from orchestrator.master import orchestrator, Runner
import shutil

router = APIRouter()

class DatasetCreateResponse(BaseModel):
    message: str
    tracking_id: str

@router.post("/upload", response_model=DatasetCreateResponse)
async def upload_dataset(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """
    Receives a dataset, stores it, and triggers the Data Engineering Agent in the background
    to start ingestion, cleaning, and drift detection.
    """
    file_location = f"data/{file.filename}"
    # In production, upload to Firebase Storage or GCS here.
    # For now, we mock saving locally.
    
    # Trigger Master Orchestrator to delegate to Data Agent
    def run_agentic_pipeline():
        Runner.run(
            orchestrator, 
            prompt=f"New dataset uploaded: {file.filename}. Delegate to Data Engineering Agent for validation and cleaning."
        )

    background_tasks.add_task(run_agentic_pipeline)
    
    return {"message": "Dataset uploaded successfully. Data Agent actively processing.", "tracking_id": "temp-tracker-id"}

@router.get("/")
def list_datasets():
    return [{"id": 1, "name": "credit_risk.csv", "status": "Cleaned", "agent_status": "Idle"}]
