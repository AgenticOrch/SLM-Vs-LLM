# Setup Guide: Real-World LLM vs SLM Multi-Agent System

This guide will help you set up and run the multi-agent email system with real Gemini API integration and Ollama SLM models.

## 📋 Prerequisites

- **Python 3.8+** installed
- **uv** package manager (or pip)
- **Ollama** installed (for SLM models)
- **Google Gemini API key** (free tier available)

---

## 🚀 Quick Start (5 minutes)

### Step 1: Install Ollama and Download SLM Model

```bash
# Install Ollama (if not already installed)
# Visit: https://ollama.ai/download
# Or use package manager:
# macOS: brew install ollama
# Linux: curl https://ollama.ai/install.sh | sh

# Pull the SLM model (qwen2.5:3b - fast and efficient)
ollama pull qwen2.5:3b

# Verify it's running
ollama list
```

### Step 2: Get Google Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key (starts with `AIza...`)

**Free Tier Limits:**
- 15 requests per minute
- 1,500 requests per day
- More than enough for testing!

### Step 3: Install Project Dependencies

```bash
# Navigate to project directory
cd /path/to/slmvsllm

# Install dependencies using uv
uv add google-generativeai
uv add tabulate
uv add pandas
uv add ollama
uv add python-dotenv

# Or using pip
pip install google-generativeai tabulate pandas ollama python-dotenv
```

### Step 4: Configure Environment Variables

```bash
# Create .env file
cp .env.example .env

# Edit .env file and add your Gemini API key
# Replace 'your_gemini_api_key_here' with your actual API key
```

Your `.env` file should look like:
```
GOOGLE_API_KEY=AIzaSyD...your_actual_key_here
```

### Step 5: Run the System

```bash
# Make sure Ollama is running
ollama serve  # In a separate terminal if not already running

# Run the multi-agent system
python main_multi_agent.py
```

---

## 📊 What You'll See

The system will:

1. **Process sample emails** through the multi-agent workflow
2. **Route intelligently** between SLM (Ollama) and LLM (Gemini) agents
3. **Track real-time metrics**:
   - Latency for each operation
   - Token usage (input/output breakdown)
   - Actual API costs
4. **Display comparison tables** showing:
   - SLM vs LLM performance
   - Cost savings analysis
   - Token efficiency

### Example Output:

```
================================================================================
📊 LLM vs SLM PERFORMANCE COMPARISON
================================================================================
+----------------+-------------+--------------+--------------+---------------+--------------+
| Model Type     | Operations  | Avg Latency  | Total Cost   | Total Tokens  | Avg Cost     |
+================+=============+==============+==============+===============+==============+
| OVERALL        | 8           | 1.234s       | $0.002156    | 12,450        | $0.000269    |
| SLM (Ollama)   | 6           | 0.891s       | $0.000006    | 8,230         | $0.000001    |
| LLM (Gemini)   | 2           | 2.145s       | $0.002150    | 4,220         | $0.001075    |
+----------------+-------------+--------------+--------------+---------------+--------------+

================================================================================
🔢 TOKEN BREAKDOWN (Input vs Output)
================================================================================
+----------------+---------------+----------------+---------------+
| Model Type     | Input Tokens  | Output Tokens  | Total Tokens  |
+================+===============+================+===============+
| SLM (Ollama)   | 5,120         | 3,110          | 8,230         |
| LLM (Gemini)   | 2,850         | 1,370          | 4,220         |
+----------------+---------------+----------------+---------------+

================================================================================
💰 COST SAVINGS ANALYSIS
================================================================================
Actual Total Cost (Mixed SLM/LLM):        $0.002156
Potential Cost (All LLM):                 $0.006450
Cost Savings from Using SLM:              $0.004294
Savings Percentage:                       66.6%
================================================================================
```

---

## 🔧 Configuration Options

### Change LLM Model

Edit `config.py`:
```python
# Options:
GEMINI_MODEL = "gemini-1.5-flash"      # Fast, cost-effective (recommended)
# GEMINI_MODEL = "gemini-1.5-pro"      # More capable, higher cost
# GEMINI_MODEL = "gemini-1.5-flash-8b" # Even faster, cheaper
# GEMINI_MODEL = "gemini-2.0-flash-exp" # Free during preview
```

### Change SLM Model

Edit `config.py`:
```python
# Options:
SLM_MODEL = "qwen2.5:3b"    # Fast, efficient (recommended)
# SLM_MODEL = "llama3.2:3b" # Alternative
# SLM_MODEL = "phi3:3b"     # Microsoft's model
# SLM_MODEL = "gemma2:2b"   # Google's lightweight model
```

---

## 📁 Project Structure

```
slmvsllm/
├── agents/                 # Agent implementations
│   ├── base_agent.py      # Base agent class
│   ├── coordinator_agent.py (SLM)
│   ├── triage_agent.py    (SLM)
│   ├── calendar_agent.py  (SLM)
│   ├── expense_agent.py   (SLM)
│   ├── response_agent.py  (LLM - Gemini)
│   └── creative_agent.py  (LLM - Gemini)
├── models/                 # Model handlers
│   ├── slm_handler.py     # Ollama integration
│   ├── gemini_handler.py  # Google Gemini integration
│   └── llm_handler.py     # Legacy (not used)
├── utils/                  # Utilities
│   └── metrics.py         # Metrics collection & comparison
├── workflow/               # Workflow components
│   └── message_bus.py     # Agent communication
├── data/                   # Sample data
│   └── sample_emails.json # Test emails
├── config.py              # Configuration
├── main_multi_agent.py    # Main orchestrator
└── .env                   # Environment variables (create this)
```

---

## 🎯 Understanding the System

### Agent Architecture

**SLM Agents (Ollama - Local/Fast/Free):**
- **Coordinator**: Routes emails to appropriate agents
- **Triage**: Classifies and extracts entities
- **Calendar**: Extracts meeting information
- **Expense**: Validates financial data

**LLM Agents (Gemini - Cloud/Powerful/Paid):**
- **Response**: Crafts empathetic, nuanced responses
- **Creative**: Generates strategic content and proposals

### Cost Model

**SLM (Ollama):**
- Infrastructure cost only (electricity, hardware)
- Effectively free for API comparison
- Tracked as $0.0000005 per token

**LLM (Gemini Flash):**
- $0.075 per 1M input tokens
- $0.30 per 1M output tokens
- Real API costs tracked

### Performance Characteristics

| Metric | SLM (Ollama) | LLM (Gemini) |
|--------|--------------|--------------|
| Latency | 0.5-2.0s | 1-3s |
| Cost/op | ~$0.0001 | ~$0.001-0.003 |
| Best for | Classification, extraction, routing | Creative, empathetic, complex reasoning |

---

## 🧪 Testing

### Basic Test
```bash
python test_setup.py
```

### Process Sample Emails
```bash
python main_multi_agent.py
```

### Custom Email
Create your own email in `data/sample_emails.json`:
```json
{
  "id": "custom-001",
  "subject": "Your Subject",
  "body": "Your email content here...",
  "from": "sender@example.com"
}
```

---

## 📈 Metrics and Analysis

### Real-Time Metrics
The system tracks:
- **Latency**: Time taken for each operation
- **Cost**: Actual API costs (Gemini) and estimated costs (Ollama)
- **Tokens**: Input and output tokens separately
- **Model Type**: Automatic classification (SLM vs LLM)

### Exported Metrics
Metrics are automatically exported to `metrics_output.json` containing:
- Summary statistics
- Detailed operation logs
- Timestamp data
- Model-specific breakdowns

### Analysis Tools
```python
from utils.metrics import MetricsCollector

# Load and analyze metrics
import json
with open('metrics_output.json') as f:
    data = json.load(f)

summary = data['summary']
print(f"Total cost: ${summary['overall']['total_cost']}")
print(f"SLM operations: {summary['slm']['operations']}")
print(f"LLM operations: {summary['llm']['operations']}")
```

---

## 🐛 Troubleshooting

### Issue: "Ollama not found"
```bash
# Check if Ollama is running
ollama list

# If not, start it
ollama serve
```

### Issue: "Model not found"
```bash
# Pull the model
ollama pull qwen2.5:3b
```

### Issue: "Invalid Gemini API key"
- Double-check your API key in `.env`
- Ensure no extra spaces or quotes
- Format: `GOOGLE_API_KEY=AIzaSyD...`

### Issue: "Rate limit exceeded"
- Free tier: 15 requests/minute
- Wait a minute or upgrade to paid tier
- Reduce number of test emails

### Issue: "Module not found"
```bash
# Reinstall dependencies
uv sync
# or
pip install -r requirements.txt
```

---

## 🚀 Next Steps

### 1. Customize Agents
- Modify agent prompts in `agents/` directory
- Add new specialized agents
- Adjust routing logic in `coordinator_agent.py`

### 2. Add Your Data
- Replace sample emails with real data
- Connect to email API (Gmail, Outlook)
- Add database persistence

### 3. Optimize Performance
- Tune model selection thresholds
- Implement caching for repeated queries
- Use async processing for parallel operations

### 4. Production Deployment
- Add error recovery and retries
- Implement rate limiting
- Set up monitoring and alerting
- Add authentication/authorization

---

## 📚 Additional Resources

- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Ollama Documentation](https://github.com/ollama/ollama)
- [Project README](README.md)
- [Project Overview](PROJECT_OVERVIEW.md)

---

## 💡 Tips for Best Results

1. **Start with Free Tier**: Test with Gemini Flash and free tier limits
2. **Monitor Costs**: Check the comparison table after each run
3. **Optimize Routing**: Adjust which tasks go to SLM vs LLM
4. **Token Awareness**: Use token breakdowns to optimize prompts
5. **Experiment**: Try different model combinations

---

## 🎉 You're Ready!

Run the system and watch the real-time comparison of SLM vs LLM performance. The metrics will show you exactly where each model excels and how much you save by using the hybrid approach.

**Questions?** Check the troubleshooting section or review the code documentation.
