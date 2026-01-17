"""
Response Agent - Crafts complex, empathetic responses
Updated to use Google Gemini for real-world LLM capabilities
"""
from agents.base_agent import BaseAgent
from models.gemini_handler import GeminiHandler
from config import GEMINI_MODEL
from typing import Dict

class ResponseAgent(BaseAgent):
    """
    Crafts complex, empathetic responses
    Uses Gemini LLM for nuanced communication with real API integration

    Reasoning:
    - Gemini excels at empathetic, context-aware responses
    - Real token counting shows actual API costs
    - Latency tracking helps optimize user experience
    """

    def __init__(self):
        super().__init__("Response", GeminiHandler(model=GEMINI_MODEL), "Communication")

    def can_handle(self, task: Dict) -> bool:
        """Handles tasks requiring empathetic/complex responses"""
        return task.get('agent_type') == 'response'

    def process(self, task: Dict) -> Dict:
        """Generate appropriate response based on context"""

        email_text = task.get('email_body', '')
        context = task.get('context', {})

        # Determine response type based on context
        sentiment = context.get('sentiment', 'neutral')
        priority = context.get('priority', 'medium')

        system_prompt = self._get_system_prompt(sentiment, priority)

        prompt = f"""Draft a response to this email. Be professional, empathetic, and solution-oriented.

Original Email:
{email_text}

Context:
- Sentiment: {sentiment}
- Priority: {priority}
- Category: {context.get('category', 'general')}

Generate an appropriate response that:
1. Acknowledges the sender's concerns/request
2. Provides clear next steps or solutions
3. Maintains appropriate tone
4. Includes a professional closing"""

        result = self.model.generate(prompt, system_prompt)
        self.log_metrics(result)

        result['agent'] = self.name
        result['task_id'] = self.create_task_id()
        result['action'] = 'send_response'
        result['draft_response'] = result['response']

        return result

    def _get_system_prompt(self, sentiment: str, priority: str) -> str:
        """Get appropriate system prompt based on context"""

        base = "You are a professional customer service representative."

        if sentiment == 'angry' or sentiment == 'negative':
            return base + " Be especially empathetic and focus on de-escalation and solutions."
        elif priority == 'urgent':
            return base + " Emphasize urgency and immediate action steps."
        else:
            return base + " Be friendly and helpful."
