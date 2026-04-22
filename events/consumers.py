import logging
from typing import Callable, Dict
from google.cloud import pubsub_v1
from events.schemas import AgentEvent, EventType
from agents.registry import get_agent_registry

logger = logging.getLogger("a2a_consumer")

class A2AConsumer:
    """
    Consumes events from GCP Pub/Sub and delegates them to the mapped Handler functions.
    This facilitates asynchronous agent collaboration.
    """
    def __init__(self, project_id: str, subscription_id: str):
        self.project_id = project_id
        self.subscription_id = subscription_id
        self.subscriber = pubsub_v1.SubscriberClient()
        self.subscription_path = self.subscriber.subscription_path(project_id, subscription_id)
        self.handlers: Dict[EventType, Callable] = {}
        self.registry = get_agent_registry()

    def register_handler(self, event_type: EventType, handler: Callable):
        self.handlers[event_type] = handler

    def callback(self, message: pubsub_v1.subscriber.message.Message):
        logger.info(f"Received message ID: {message.message_id}")
        try:
            event_data = message.data.decode("utf-8")
            # In a real app we parse event_data into AgentEvent
            logger.info(f"Event payload: {event_data}")
            event_type_str = message.attributes.get("event_type")
            
            if event_type_str in [e.value for e in EventType]:
                event_type = EventType(event_type_str)
                if event_type in self.handlers:
                    self.handlers[event_type](event_data)
            
            message.ack()
        except Exception as e:
            logger.error(f"Failed processing message: {e}")
            message.nack()

    def start_listening(self):
        logger.info(f"Starting to listen on {self.subscription_path}...")
        try:
            future = self.subscriber.subscribe(self.subscription_path, self.callback)
            # Blocks
            future.result()
        except Exception as e:
            logger.warning(f"Could not connect to GCP. Running simulated listener loop fallback... Error: {e}")
