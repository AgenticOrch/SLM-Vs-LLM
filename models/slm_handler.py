"""
Small Language Model Handler - Optimized for fast, cost-effective processing
Enhanced with detailed metrics tracking matching Gemini handler
"""
import ollama
import json
import time
from typing import Dict, Any
from config import SLM_MODEL, SLM_COST_PER_TOKEN

class SLMHandler:
    """Handler for Small Language Models (SLM) using Ollama"""

    def __init__(self, model: str = SLM_MODEL):
        self.model = model

        # Enhanced token tracking - separate input/output for comparison with Gemini
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cost = 0.0

    def generate(self, prompt: str, system_prompt: str = "", format: str = "text") -> Dict[str, Any]:
        """
        Generate response using SLM

        Args:
            prompt: User prompt
            system_prompt: System instructions
            format: Response format ('text' or 'json')

        Returns:
            Dictionary with response, latency, cost, and token usage

        Reasoning:
        - Ollama provides separate token counts for prompt and response
        - prompt_eval_count: Input tokens (your prompt + system prompt)
        - eval_count: Output tokens (model's generated response)
        - This matches Gemini's input/output token structure for fair comparison

        Reference: https://github.com/ollama/ollama/blob/main/docs/api.md#generate-a-completion
        """
        start_time = time.time()

        try:
            response = ollama.generate(
                model=self.model,
                prompt=prompt,
                system=system_prompt,
                format='json' if format == 'json' else None
            )

            latency = time.time() - start_time

            # Extract separate token counts for fair comparison with Gemini
            # Reasoning: Separating input/output helps identify optimization opportunities
            input_tokens = response.get('prompt_eval_count', 0)  # Prompt tokens
            output_tokens = response.get('eval_count', 0)         # Generated tokens
            total_tokens = input_tokens + output_tokens

            # Calculate cost based on total tokens
            # Note: Most local SLM costs are near-zero, but we track for comparison
            cost = total_tokens * SLM_COST_PER_TOKEN

            # Update tracking metrics
            self.total_input_tokens += input_tokens
            self.total_output_tokens += output_tokens
            self.total_cost += cost

            return {
                'response': response['response'],
                'model': self.model,
                'latency': latency,
                'input_tokens': input_tokens,
                'output_tokens': output_tokens,
                'total_tokens': total_tokens,
                'cost': cost,
                'success': True
            }

        except Exception as e:
            return {
                'response': '',
                'model': self.model,
                'latency': time.time() - start_time,
                'input_tokens': 0,
                'output_tokens': 0,
                'total_tokens': 0,
                'cost': 0,
                'success': False,
                'error': str(e)
            }

    def extract_structured_data(self, text: str, schema: Dict) -> Dict[str, Any]:
        """
        Extract structured data from text using SLM

        Args:
            text: Input text to analyze
            schema: Expected output schema (as a dictionary describing the structure)

        Returns:
            Dictionary with parsed data, latency, and cost
        """
        system_prompt = """You are a precise data extraction assistant.
Extract information from the text according to the provided schema.
Return ONLY valid JSON matching the schema. Do not include any explanations."""

        prompt = f"""Extract structured information from this text.

Text to analyze:
{text}

Expected output schema:
{json.dumps(schema, indent=2)}

Return the extracted data in JSON format matching the schema exactly."""

        result = self.generate(prompt, system_prompt, format='json')

        if result['success']:
            try:
                parsed_data = json.loads(result['response'])
                result['parsed_data'] = parsed_data
            except json.JSONDecodeError as e:
                result['parsed_data'] = None
                result['parse_error'] = str(e)

        return result

    def get_stats(self) -> Dict[str, Any]:
        """
        Get comprehensive usage statistics

        Returns:
            Dictionary with model usage stats including token breakdown

        Reasoning:
        - Matches Gemini handler's stats format for easy comparison
        - Separate input/output tokens show where tokens are used
        - Helps identify optimization opportunities
        """
        return {
            'model': self.model,
            'total_input_tokens': self.total_input_tokens,
            'total_output_tokens': self.total_output_tokens,
            'total_tokens': self.total_input_tokens + self.total_output_tokens,
            'total_cost': self.total_cost,
            'cost_per_token': SLM_COST_PER_TOKEN
        }
