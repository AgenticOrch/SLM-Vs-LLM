"""
Message Bus - Central communication hub for agent coordination
"""
from typing import Dict, List, Callable
from collections import defaultdict
from datetime import datetime

class MessageBus:
    """
    Central message bus for agent communication
    Implements publish-subscribe pattern
    """

    def __init__(self):
        self.subscribers = defaultdict(list)
        self.message_history = []

    def subscribe(self, event_type: str, handler: Callable):
        """Subscribe to an event type"""
        self.subscribers[event_type].append(handler)

    def publish(self, event_type: str, message: Dict):
        """Publish message to all subscribers"""

        self.message_history.append({
            'event_type': event_type,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })

        # Notify all subscribers
        for handler in self.subscribers.get(event_type, []):
            try:
                handler(message)
            except Exception as e:
                print(f"Error in handler: {str(e)}")

    def get_history(self, event_type: str = None) -> List[Dict]:
        """Get message history, optionally filtered by type"""
        if event_type:
            return [m for m in self.message_history if m['event_type'] == event_type]
        return self.message_history
