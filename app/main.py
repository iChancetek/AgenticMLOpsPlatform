from fastapi import FastAPI, BackgroundTasks, Depends
from fastapi.middleware.cors import CORSMiddleware
import logging

from .api import datasets, models, training, predictions, monitoring, auth

# Setup Logging for Observability
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("mlops_backend")

app = FastAPI(
    title="Observable Agentic MLOps Platform",
    description="FastAPI Backend governing the Agentic ML workflows.",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(datasets.router, prefix="/datasets", tags=["Datasets"])
app.include_router(models.router, prefix="/models", tags=["Models"])
app.include_router(training.router, prefix="/training", tags=["Training"])
app.include_router(predictions.router, prefix="/predictions", tags=["Predictions"])
app.include_router(monitoring.router, prefix="/monitoring", tags=["Monitoring & Retraining"])

@app.get("/health")
def health_check():
    return {"status": "ok", "subsystems": ["db", "pubsub"]}

@app.on_event("startup")
async def startup_event():
    logger.info("Starting MLOps Platform Backend...")
    # Setup background Pub/Sub consumers here
