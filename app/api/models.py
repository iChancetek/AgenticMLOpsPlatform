from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_models():
    """
    Returns registered models in the staging/production registry.
    """
    return [
        {
            "id": "mdl_111",
            "name": "RandomForest_Credit",
            "version": "v1",
            "metrics": {"F1": 0.92, "Loss": 0.08},
            "status": "Deployed",
            "explainability": "Selected because: Highest F1 score"
        }
    ]

@router.post("/{model_id}/approve")
def approve_model(model_id: str):
    """
    Human-in-the-loop endpoint. Unlocks the MLOps agent to proceed with deployment.
    """
    return {"message": f"Model {model_id} approved. Triggering MLOps Agent for staging."}
