"""
Base Agent Class - Foundation for all specialized agents
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from datetime import datetime
import uuid

class BaseAgent(ABC):
    """Base class for all agents in the system"""

    def __init__(self, name: str, model_handler, role: str):
        self.name = name
        self.role = role
        self.model = model_handler
        self.task_count = 0
        self.total_latency = 0
        self.total_cost = 0

    @abstractmethod
    def can_handle(self, task: Dict) -> bool:
        """Determine if this agent can handle the task"""
        pass

    @abstractmethod
    def process(self, task: Dict) -> Dict:
        """Process the task and return results"""
        pass

    def create_task_id(self) -> str:
        """Generate unique task ID"""
        return f"{self.name}_{uuid.uuid4().hex[:8]}"

    def log_metrics(self, result: Dict):
        """Log agent performance metrics"""
        self.task_count += 1
        if 'latency' in result:
            self.total_latency += result['latency']
        if 'cost' in result:
            self.total_cost += result['cost']

    def get_stats(self) -> Dict:
        """Get agent statistics"""
        return {
            "agent_name": self.name,
            "role": self.role,
            "tasks_processed": self.task_count,
            "total_latency": self.total_latency,
            "avg_latency": self.total_latency / self.task_count if self.task_count > 0 else 0,
            "total_cost": self.total_cost,
            "avg_cost": self.total_cost / self.task_count if self.task_count > 0 else 0
        }

    def __repr__(self):
        return f"{self.name} ({self.role})"
