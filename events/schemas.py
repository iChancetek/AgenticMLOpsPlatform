from enum import Enum
from pydantic import BaseModel, Field
from typing import Any, Dict, Optional
import uuid
from datetime import datetime, timezone

class EventType(str, Enum):
    DATA_READY = "DATA_READY"
    MODEL_TRAINED = "MODEL_TRAINED"
    DRIFT_DETECTED = "DRIFT_DETECTED"
    DEPLOYMENT_REQUESTED = "DEPLOYMENT_REQUESTED"
    RETRAIN_TRIGGERED = "RETRAIN_TRIGGERED"
    TEST_FAILURE = "TEST_FAILURE"

class AgentEvent(BaseModel):
    event_type: EventType
    payload: Dict[str, Any]
    source_agent: str
    target_agent: Optional[str] = None
    correlation_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
