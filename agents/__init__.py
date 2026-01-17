"""
Specialized agents for email processing
"""

from .base_agent import BaseAgent
from .coordinator_agent import CoordinatorAgent
from .triage_agent import TriageAgent
from .calendar_agent import CalendarAgent
from .expense_agent import ExpenseAgent
from .response_agent import ResponseAgent
from .creative_agent import CreativeAgent

__all__ = [
    'BaseAgent',
    'CoordinatorAgent',
    'TriageAgent',
    'CalendarAgent',
    'ExpenseAgent',
    'ResponseAgent',
    'CreativeAgent'
]
