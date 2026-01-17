"""
Configuration for Multi-Agent Email System
Real-world implementation with Gemini LLM and Ollama SLM
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

# Small Language Model (SLM) - Ollama Local Models
# Used for: Fast, cost-effective processing (routing, extraction, classification)
SLM_MODEL = "qwen2.5:3b"  # Fast, efficient small model
# Alternatives: "llama3.2:3b", "phi3:3b", "gemma2:2b"

# Large Language Model (LLM) - Google Gemini API
# Used for: Complex reasoning, creative content, empathetic responses
GEMINI_MODEL = "gemini-3-pro-preview"  # Most powerful model for multimodal & agentic tasks
# Alternatives: "gemini-2.0-flash", "gemini-1.5-pro-latest", "gemini-1.5-flash-latest"

# Legacy LLM Model (kept for backward compatibility)
LLM_MODEL = "llama3.2:latest"  # Not used in new implementation

# ============================================================================
# API CONFIGURATION
# ============================================================================

# Ollama Configuration (for SLM)
OLLAMA_BASE_URL = "http://localhost:11434"

# Google Gemini API Configuration (for LLM)
# Get your API key from: https://makersuite.google.com/app/apikey
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')

# ============================================================================
# COST CONFIGURATION (Real-world pricing as of January 2025)
# ============================================================================

# SLM Costs (Ollama - Local/Self-hosted)
# Reasoning: Local models have infrastructure costs (electricity, hardware)
# but no per-token API costs. We use a nominal cost for comparison.
# Reference: Assuming $0.50/hour compute, ~1M tokens/hour = $0.0000005/token
SLM_COST_PER_TOKEN = 0.0000005  # Effectively free, but tracked for comparison

# Gemini LLM Costs (per million tokens)
# Reference: https://ai.google.dev/pricing (January 2025)
# Note: Model names updated to current API version
GEMINI_PRICING = {
    'gemini-3-pro-preview': {
        'input_per_million': 2.00,    # $2.00 per 1M input tokens (prompts <= 200k)
        'output_per_million': 12.00   # $12.00 per 1M output tokens (including thinking)
    },
    'gemini-2.0-flash': {
        'input_per_million': 0.10,    # $0.10 per 1M input tokens
        'output_per_million': 0.40    # $0.40 per 1M output tokens
    },
    'gemini-1.5-flash-latest': {
        'input_per_million': 0.075,   # $0.075 per 1M input tokens
        'output_per_million': 0.30    # $0.30 per 1M output tokens
    },
    'gemini-1.5-pro-latest': {
        'input_per_million': 1.25,    # $1.25 per 1M input tokens
        'output_per_million': 5.00    # $5.00 per 1M output tokens
    },
    'gemini-1.5-flash-8b-latest': {
        'input_per_million': 0.0375,  # $0.0375 per 1M input tokens
        'output_per_million': 0.15    # $0.15 per 1M output tokens
    },
    'gemini-2.0-flash-exp': {
        'input_per_million': 0.0,     # Free during preview period
        'output_per_million': 0.0
    }
}

# Legacy cost configuration (kept for backward compatibility)
LLM_COST_PER_TOKEN = 0.00001  # Not used in new implementation

# ============================================================================
# MODEL SELECTION STRATEGY
# ============================================================================

# When to use SLM (Ollama):
# - Email classification and triage
# - Structured data extraction (dates, amounts, entities)
# - Simple routing decisions
# - Pattern matching and validation
# - Cost: ~$0.0001 per operation
# - Latency: 0.5-2 seconds

# When to use LLM (Gemini):
# - Complex reasoning and analysis
# - Creative content generation
# - Empathetic customer responses
# - Strategic planning and proposals
# - Cost: ~$0.001-0.003 per operation
# - Latency: 1-3 seconds

# ============================================================================
# AGENT CONFIGURATION
# ============================================================================

# Expense Agent Settings
EXPENSE_AUTO_APPROVE_THRESHOLD = 5000  # Auto-approve expenses under $5000

# Coordinator Agent Settings
ENABLE_LLM_ESCALATION = True  # Allow escalation to Gemini for complex tasks
LLM_ESCALATION_THRESHOLD = 0.7  # Confidence threshold for LLM escalation (0-1)

# ============================================================================
# SYSTEM CONFIGURATION
# ============================================================================

MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

# Metrics Collection
ENABLE_DETAILED_METRICS = True  # Track detailed token and cost metrics
ENABLE_COMPARISON_MODE = True   # Show SLM vs LLM comparison in output

# ============================================================================
# ENVIRONMENT SETUP INSTRUCTIONS
# ============================================================================
"""
To set up this system:

1. Install Ollama and pull the SLM model:
   ollama pull qwen2.5:3b

2. Get Google Gemini API key:
   Visit: https://makersuite.google.com/app/apikey

3. Create .env file in project root:
   GOOGLE_API_KEY=your_api_key_here

4. Install dependencies:
   uv add google-generativeai tabulate pandas

5. Run the system:
   python main_multi_agent.py
"""
