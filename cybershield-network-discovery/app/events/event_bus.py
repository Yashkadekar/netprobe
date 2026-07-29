import asyncio
from typing import Callable, List, Dict
from app.events.platform_events import BasePlatformEvent
from app.core.logging import logger

class PlatformEventBus:
    def __init__(self):
        self._subscribers: Dict[str, List[Callable]] = {}

    def subscribe(self, event_name: str, handler: Callable):
        if event_name not in self._subscribers:
            self._subscribers[event_name] = []
        self._subscribers[event_name].append(handler)
        logger.info(f"Subscribed handler '{handler.__name__}' to event '{event_name}'.")

    async def publish(self, event: BasePlatformEvent):
        logger.info(f"Publishing event '{event.event_name}' (ID: {event.event_id}).")
        handlers = self._subscribers.get(event.event_name, [])
        for h in handlers:
            try:
                if asyncio.iscoroutinefunction(h):
                    await h(event)
                else:
                    h(event)
            except Exception as e:
                logger.error(f"Error executing handler '{h.__name__}' for event '{event.event_name}': {e}")

event_bus = PlatformEventBus()
