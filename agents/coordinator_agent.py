"""
Coordinator Agent - Master orchestrator that routes tasks to appropriate agents
"""
from typing import Dict, List
from datetime import datetime
from agents.base_agent import BaseAgent
from models.slm_handler import SLMHandler
import json

class CoordinatorAgent(BaseAgent):
    """
    Master coordinator - routes tasks to appropriate agents
    Uses SLM (Ollama) for routing decisions
    """

    def __init__(self):
        super().__init__("Coordinator", SLMHandler(), "Orchestration")
        self.routing_history = []

    def can_handle(self, task: Dict) -> bool:
        """Coordinator handles all incoming tasks"""
        return True

    def process(self, task: Dict) -> Dict:
        """Analyze email and route to appropriate agent"""

        email_text = task.get('email_body', '')

        system_prompt = """You are an email routing coordinator.
Analyze the email and determine which agent should handle it.
Return ONLY valid JSON."""

        prompt = f"""Analyze this email and determine the best agent to handle it.

Email: {email_text}

Available agents:
- triage: For classification, priority assessment, initial analysis
- calendar: For meeting requests, scheduling, availability
- expense: For expense reports, reimbursements, financial data
- response: For complex responses requiring empathy/negotiation
- creative: For content creation, proposals, strategic communications

Return JSON with:
{{
    "primary_agent": "agent_name",
    "reason": "brief explanation",
    "priority": "low/medium/high/urgent",
    "requires_llm": true/false,
    "secondary_agents": ["optional list of agents to consult"]
}}"""

        result = self.model.generate(prompt, system_prompt, format="json")
        self.log_metrics(result)

        # Parse routing decision
        try:
            routing_decision = json.loads(result['response'])
            routing_decision['coordinator_task_id'] = self.create_task_id()
            routing_decision['timestamp'] = datetime.now().isoformat()

            self.routing_history.append(routing_decision)

            return {
                **result,
                'routing_decision': routing_decision
            }
        except json.JSONDecodeError:
            # Fallback routing
            return {
                **result,
                'routing_decision': {
                    'primary_agent': 'triage',
                    'reason': 'Failed to parse routing decision',
                    'priority': 'medium',
                    'requires_llm': False
                }
            }

    def get_routing_stats(self) -> Dict:
        """Get routing statistics"""
        if not self.routing_history:
            return {}

        from collections import Counter

        agents = [r['primary_agent'] for r in self.routing_history]
        priorities = [r['priority'] for r in self.routing_history]
        llm_usage = sum(1 for r in self.routing_history if r.get('requires_llm'))

        return {
            "total_routed": len(self.routing_history),
            "agent_distribution": dict(Counter(agents)),
            "priority_distribution": dict(Counter(priorities)),
            "llm_escalations": llm_usage,
            "slm_only": len(self.routing_history) - llm_usage
        }
