"""
Triage Agent - First-line classification and prioritization
"""
from typing import Dict
from agents.base_agent import BaseAgent
from models.slm_handler import SLMHandler
import json

class TriageAgent(BaseAgent):
    """
    First-line triage - classifies and prioritizes emails
    Uses SLM for fast classification
    """

    def __init__(self):
        super().__init__("Triage", SLMHandler(), "Classification")

    def can_handle(self, task: Dict) -> bool:
        """Handles general classification tasks"""
        return task.get('agent_type') == 'triage'

    def process(self, task: Dict) -> Dict:
        """Classify and prioritize email"""

        email_text = task.get('email_body', '')

        schema = {
            "category": "string (meeting/expense/complaint/inquiry/spam/other)",
            "priority": "string (low/medium/high/urgent)",
            "sentiment": "string (positive/neutral/negative/angry)",
            "requires_immediate_response": "boolean",
            "key_topics": ["list of strings"],
            "mentioned_entities": {
                "people": ["list of names"],
                "dates": ["list of dates"],
                "amounts": ["list of monetary values"]
            },
            "escalate_to_llm": "boolean",
            "escalation_reason": "string (if escalate_to_llm is true)"
        }

        result = self.model.extract_structured_data(email_text, schema)
        self.log_metrics(result)

        # Add triage-specific metadata
        result['agent'] = self.name
        result['task_id'] = self.create_task_id()

        return result
