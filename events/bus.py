import json
import logging
from google.cloud import pubsub_v1
from .schemas import AgentEvent

logger = logging.getLogger("a2a_bus")

class A2AEventBus:
    """
    Central abstraction for Agent-to-Agent communication over Google Cloud Pub/Sub.
    """
    def __init__(self, project_id: str = "agentic-mlops", topic_id: str = "agent-events"):
        self.project_id = project_id
        self.topic_id = topic_id
        # Mocks real google.cloud.pubsub for local execution if credentials aren't perfectly mapped
        self.publisher = pubsub_v1.PublisherClient()
        self.topic_path = self.publisher.topic_path(project_id, topic_id)

    def publish(self, event: AgentEvent) -> str:
        """
        Publishes a strictly typed AgentEvent to the Pub/Sub bus.
        """
        data_str = event.model_dump_json()
        data = data_str.encode("utf-8")
        
        logger.info(f"[A2A Bus] Publishing event {event.event_type} from {event.source_agent}")
        try:
            future = self.publisher.publish(
                self.topic_path, 
                data,
                event_type=event.event_type.value,
                source_agent=event.source_agent
            )
            message_id = future.result()
            logger.info(f"[A2A Bus] Message ID: {message_id}")
            return message_id
        except Exception as e:
            # Fallback to local simulated bus for dev environments
            logger.warning(f"GCP Pub/Sub not fully configured, falling back to local simulation. Error: {e}")
            logger.info(f"[SIMULATED PUB/SUB PUBLISH]: {data_str}")
            return "simulated_message_id"
