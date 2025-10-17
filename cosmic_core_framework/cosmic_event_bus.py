# cosmic_event_bus.py - simple pub/sub for internal events
from collections import defaultdict
from typing import Callable, Any

class EventBus:
    def __init__(self):
        self.subscribers = defaultdict(list)

    def subscribe(self, topic: str, fn: Callable[[Any], None]):
        self.subscribers[topic].append(fn)

    def publish(self, topic: str, payload: Any):
        for fn in self.subscribers.get(topic, []):
            try:
                fn(payload)
            except Exception:
                pass

_global_bus = EventBus()
