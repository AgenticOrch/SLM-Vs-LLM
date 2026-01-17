"""
Creative Agent - Handles content creation and strategic communications
Updated to use Google Gemini for real-world creative capabilities
"""
from agents.base_agent import BaseAgent
from models.gemini_handler import GeminiHandler
from config import GEMINI_MODEL
from typing import Dict

class CreativeAgent(BaseAgent):
    """
    Handles content creation and strategic communications
    Uses Gemini LLM for creative and strategic tasks with real API integration

    Reasoning:
    - Gemini's strong creative and reasoning capabilities
    - Real cost tracking for content generation tasks
    - Token metrics show efficiency of creative workflows
    """

    def __init__(self):
        super().__init__("Creative", GeminiHandler(model=GEMINI_MODEL), "Content Creation")

    def can_handle(self, task: Dict) -> bool:
        """Handles creative/strategic tasks"""
        return task.get('agent_type') == 'creative'

    def process(self, task: Dict) -> Dict:
        """Generate creative or strategic content"""

        email_text = task.get('email_body', '')
        task_type = task.get('creative_task', 'proposal')

        system_prompt = """You are a creative professional skilled at crafting
compelling business communications, proposals, and strategic content."""

        prompts = {
            'proposal': f"Based on this request, draft a compelling business proposal:\n\n{email_text}",
            'negotiation': f"Craft a diplomatic negotiation response to:\n\n{email_text}",
            'partnership': f"Draft a strategic partnership response to:\n\n{email_text}",
            'marketing': f"Create engaging marketing content based on:\n\n{email_text}"
        }

        prompt = prompts.get(task_type, prompts['proposal'])

        result = self.model.generate(prompt, system_prompt)
        self.log_metrics(result)

        result['agent'] = self.name
        result['task_id'] = self.create_task_id()
        result['action'] = 'review_and_send'
        result['creative_content'] = result['response']

        return result
