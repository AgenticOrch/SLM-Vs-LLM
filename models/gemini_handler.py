"""
Large Language Model Handler - Google Gemini API Integration
Real-world implementation with accurate token counting and cost tracking
"""
import google.generativeai as genai
import json
import time
from typing import Dict, Any, Optional
import os

class GeminiHandler:
    """Handler for Google Gemini models with real API integration"""

    def __init__(self, model: str = "gemini-3-pro-preview", api_key: Optional[str] = None):
        """
        Initialize Gemini handler

        Args:
            model: Gemini model name (default: gemini-3-pro-preview)
            api_key: Google API key (if None, reads from environment)
        """
        self.model_name = model
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY')

        # Configure the API
        genai.configure(api_key=self.api_key)

        # Initialize the model
        self.model = genai.GenerativeModel(model_name=self.model_name)

        # Token and cost tracking
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cost = 0.0

        # Pricing per 1M tokens (as of Jan 2025)
        # Reference: https://ai.google.dev/pricing
        self.pricing = self._get_pricing()

    def _get_pricing(self) -> Dict[str, float]:
        """
        Get pricing for different Gemini models

        Returns:
            Dictionary with input and output token prices per million tokens

        Pricing Reference (Google AI Pricing - January 2025):
        - Gemini 3 Pro Preview: $2.00/1M input, $12.00/1M output (most powerful)
        - Gemini 2.0 Flash: $0.10/1M input, $0.40/1M output
        - Gemini 1.5 Flash: $0.075/1M input, $0.30/1M output
        - Gemini 1.5 Pro: $1.25/1M input, $5.00/1M output

        Source: https://ai.google.dev/pricing
        """
        pricing_table = {
            # Gemini 3 Pro Preview - Most powerful model
            'gemini-3-pro-preview': {
                'input_per_million': 2.00,   # $2.00 per 1M input (prompts <= 200k)
                'output_per_million': 12.00  # $12.00 per 1M output (including thinking)
            },
            'gemini-2.0-flash': {
                'input_per_million': 0.10,
                'output_per_million': 0.40
            },
            'gemini-1.5-flash-latest': {
                'input_per_million': 0.075,
                'output_per_million': 0.30
            },
            'gemini-1.5-pro-latest': {
                'input_per_million': 1.25,
                'output_per_million': 5.00
            },
            'gemini-2.0-flash-exp': {
                'input_per_million': 0.0,  # Free during preview
                'output_per_million': 0.0
            },
            'gemini-1.5-flash-8b-latest': {
                'input_per_million': 0.0375,
                'output_per_million': 0.15
            }
        }

        # Default to gemini-3-pro-preview pricing if model not found
        return pricing_table.get(self.model_name, pricing_table['gemini-3-pro-preview'])

    def _calculate_cost(self, input_tokens: int, output_tokens: int) -> float:
        """
        Calculate cost based on token usage

        Args:
            input_tokens: Number of input tokens (prompt)
            output_tokens: Number of output tokens (response)

        Returns:
            Total cost in USD

        Reasoning:
        - Google charges separately for input and output tokens
        - Prices are per million tokens, so we divide by 1,000,000
        - Formula: (input_tokens * price_per_million / 1M) + (output_tokens * price_per_million / 1M)
        """
        input_cost = (input_tokens * self.pricing['input_per_million']) / 1_000_000
        output_cost = (output_tokens * self.pricing['output_per_million']) / 1_000_000
        return input_cost + output_cost

    def generate(self, prompt: str, system_prompt: str = "", format: str = "text") -> Dict[str, Any]:
        """
        Generate response using Gemini API

        Args:
            prompt: User prompt/question
            system_prompt: System instructions (prepended to prompt)
            format: Response format ('text' or 'json')

        Returns:
            Dictionary with response, latency, cost, and token usage

        Reasoning:
        - Gemini doesn't have separate system_prompt parameter like OpenAI
        - We prepend system instructions to the user prompt
        - JSON mode in Gemini requires specific generation config
        - Token counting is done via usage_metadata from API response
        """
        start_time = time.time()

        try:
            # Combine system prompt and user prompt
            # Reasoning: Gemini treats everything as a single prompt
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt

            # Configure generation parameters
            generation_config = {}
            if format == 'json':
                # JSON mode requires response_mime_type parameter
                # Reference: https://ai.google.dev/gemini-api/docs/json-mode
                generation_config['response_mime_type'] = 'application/json'

            # Generate response
            response = self.model.generate_content(
                full_prompt,
                generation_config=generation_config
            )

            # Calculate latency
            latency = time.time() - start_time

            # Extract token usage from metadata
            # Reasoning: Gemini provides accurate token counts in usage_metadata
            # Reference: https://ai.google.dev/gemini-api/docs/tokens
            usage_metadata = response.usage_metadata
            input_tokens = usage_metadata.prompt_token_count
            output_tokens = usage_metadata.candidates_token_count
            total_tokens = usage_metadata.total_token_count

            # Calculate cost
            cost = self._calculate_cost(input_tokens, output_tokens)

            # Update totals
            self.total_input_tokens += input_tokens
            self.total_output_tokens += output_tokens
            self.total_cost += cost

            return {
                'response': response.text,
                'model': self.model_name,
                'latency': latency,
                'input_tokens': input_tokens,
                'output_tokens': output_tokens,
                'total_tokens': total_tokens,
                'cost': cost,
                'success': True
            }

        except Exception as e:
            # Handle errors gracefully
            return {
                'response': '',
                'model': self.model_name,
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
        Extract structured data from text using Gemini with JSON mode

        Args:
            text: Input text to analyze
            schema: Expected output schema

        Returns:
            Dictionary with parsed data, latency, and cost

        Reasoning:
        - Gemini's JSON mode ensures valid JSON responses
        - We describe the schema in the prompt for better accuracy
        - Error handling for JSON parsing included as fallback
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

    def generate_creative_content(self, prompt: str, content_type: str = "general") -> Dict[str, Any]:
        """
        Generate creative content using Gemini

        Args:
            prompt: Creative brief or request
            content_type: Type of content (proposal, negotiation, etc.)

        Returns:
            Dictionary with generated content, latency, and cost

        Reasoning:
        - Different content types require different system prompts
        - Gemini excels at creative tasks with proper prompting
        """
        system_prompts = {
            'proposal': """You are an expert business proposal writer.
Create compelling, professional proposals that are persuasive and well-structured.""",
            'negotiation': """You are a skilled negotiator.
Craft diplomatic, strategic responses that maintain relationships while achieving objectives.""",
            'creative': """You are a creative content strategist.
Generate engaging, innovative content that captures attention and communicates effectively.""",
            'general': """You are a professional communication expert.
Create clear, effective business communications."""
        }

        system_prompt = system_prompts.get(content_type, system_prompts['general'])

        return self.generate(prompt, system_prompt)

    def get_stats(self) -> Dict[str, Any]:
        """
        Get comprehensive usage statistics

        Returns:
            Dictionary with model usage stats including token breakdown

        Reasoning:
        - Separate input/output tokens help understand cost drivers
        - Total cost shows real API expenses
        - Average tokens per call helps optimization
        """
        return {
            'model': self.model_name,
            'total_input_tokens': self.total_input_tokens,
            'total_output_tokens': self.total_output_tokens,
            'total_tokens': self.total_input_tokens + self.total_output_tokens,
            'total_cost': self.total_cost,
            'pricing': self.pricing
        }
