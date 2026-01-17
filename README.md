# Multi-Agent Email Assistant System

A sophisticated heterogeneous multi-agent system where specialized agents collaborate to process emails. Each agent uses the most appropriate model (SLM or LLM) for its specific task.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    INCOMING EMAIL                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│  🎯 COORDINATOR AGENT (SLM)                                 │
│  - Routes emails to appropriate agents                       │
│  - Manages workflow orchestration                            │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ 📋 TRIAGE   │  │ 📅 CALENDAR │  │ 💰 EXPENSE  │
│ AGENT (SLM) │  │ AGENT (SLM) │  │ AGENT (SLM) │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       │ High Priority  │ Complex        │ Needs Review
       │ Cases          │ Scheduling     │
       ▼                ▼                ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ 🤝 RESPONSE │  │ 🎨 CREATIVE │  │ ✅ APPROVAL │
│ AGENT (LLM) │  │ AGENT (LLM) │  │ AGENT (LLM) │
└─────────────┘  └─────────────┘  └─────────────┘
```

## Features

- **Intelligent Routing**: Coordinator agent analyzes emails and routes to appropriate specialists
- **Cost Optimization**: SLM agents handle 70-80% of routine work at near-zero cost
- **Specialized Agents**: Each agent is optimized for specific tasks
- **Flexible Escalation**: Automatically escalates to LLM agents when complexity requires it
- **Scalable Architecture**: Easy to add new specialized agents

## Project Structure

```
multi-agent-email-system/
├── requirements.txt
├── .env
├── config.py
├── models/
│   ├── __init__.py
│   ├── slm_handler.py
│   └── llm_handler.py
├── agents/
│   ├── __init__.py
│   ├── base_agent.py
│   ├── coordinator_agent.py
│   ├── triage_agent.py
│   ├── calendar_agent.py
│   ├── expense_agent.py
│   ├── response_agent.py
│   └── creative_agent.py
├── workflow/
│   ├── __init__.py
│   └── message_bus.py
├── data/
│   └── sample_emails.json
├── utils/
│   ├── __init__.py
│   └── metrics.py
├── main_multi_agent.py
└── visualize_agents.py
```

## Installation

1. **Clone and setup:**
```bash
cd /path/to/slmvsllm
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Ensure Ollama is running with required models:**
```bash
# Check Ollama is running
ollama list

# Pull required models if needed
ollama pull qwen2.5:3b
ollama pull llama3.2:latest
```

4. **Configure environment (optional):**
```bash
cp .env.example .env
# Edit .env with your preferences
```

## Usage

### Run the Multi-Agent System

Process emails through the complete multi-agent workflow:

```bash
python main_multi_agent.py
```

This will:
- Load sample emails
- Route each email through the coordinator
- Process with appropriate specialized agents
- Display workflow details and metrics
- Show system-wide statistics

### Generate Visualizations

Create visual representations of agent workflows:

```bash
python visualize_agents.py
```

This generates:
- Individual workflow diagrams for each email
- Agent usage distribution charts
- Routing decision pie charts
- Latency comparison charts

## Agent Descriptions

### Coordinator Agent (SLM)
- **Role**: Master orchestrator
- **Function**: Analyzes incoming emails and routes to appropriate agents
- **Model**: Small Language Model for fast routing decisions

### Triage Agent (SLM)
- **Role**: Classification specialist
- **Function**: Categorizes emails, assesses priority, extracts key information
- **Model**: SLM for fast, structured data extraction

### Calendar Agent (SLM)
- **Role**: Scheduling specialist
- **Function**: Extracts meeting details, creates calendar events
- **Model**: SLM for precise date/time extraction

### Expense Agent (SLM)
- **Role**: Financial processing specialist
- **Function**: Validates expense reports, handles approvals
- **Model**: SLM for accurate numerical extraction
- **Features**: Auto-approves expenses under $5,000

### Response Agent (LLM)
- **Role**: Communication specialist
- **Function**: Crafts empathetic, complex responses
- **Model**: LLM for nuanced, contextual communication
- **Used for**: Complaints, negotiations, sensitive matters

### Creative Agent (LLM)
- **Role**: Content creation specialist
- **Function**: Creates proposals, strategic communications
- **Model**: LLM for creative, persuasive content

## Key Advantages

### 1. Specialization
Each agent becomes an expert at its specific task, using the most appropriate model.

### 2. Cost Optimization
- SLM agents: ~$0.000001 per token (near-zero cost)
- LLM agents: ~$0.00001 per token (10x more expensive)
- System uses SLMs for 70-80% of work

### 3. Flexibility
Easy to add new agents (e.g., InvoiceAgent, ContractAgent) without changing existing ones.

### 4. Parallel Processing
Multiple agents can work simultaneously on different parts of complex emails.

### 5. Fault Isolation
If one agent fails, others continue working.

### 6. Observable
Clear visibility into which agents handle what, making debugging easier.

## Example Output

```
======================================================================
📧 Processing Email: Urgent: Client Meeting Tomorrow
======================================================================

🎯 Step 1: Coordinator analyzing email...
   → Routed to: calendar
   → Priority: high
   → Reason: Meeting scheduling request with urgency
   → Latency: 0.892s

🤖 Step 2: Calendar Agent processing...
   → Action: create_calendar_event
   → Latency: 1.234s
   → Cost: $0.0012
   → Extracted Data: {
         "meeting_type": "review",
         "proposed_dates": ["2024-01-13"],
         "duration_minutes": 60,
         ...
      }

======================================================================
✅ Workflow Complete
   Total Agents: 2
   Total Latency: 2.126s
   Total Cost: $0.0012
======================================================================
```

## Extending the System

### Add a New Agent

1. Create agent file in `agents/`:

```python
from agents.base_agent import BaseAgent
from models.slm_handler import SLMHandler

class InvoiceAgent(BaseAgent):
    """Processes invoices"""

    def __init__(self):
        super().__init__("Invoice", SLMHandler(), "Invoice Processing")

    def can_handle(self, task: Dict) -> bool:
        return task.get('agent_type') == 'invoice'

    def process(self, task: Dict) -> Dict:
        # Your implementation
        pass
```

2. Register in `main_multi_agent.py`:

```python
self.invoice = InvoiceAgent()
self.agents['invoice'] = self.invoice
```

3. Update coordinator routing logic to include new agent type.

## Performance Metrics

The system tracks:
- **Per-Agent Metrics**: Tasks processed, average latency, average cost
- **Routing Statistics**: Agent distribution, escalation rates
- **Workflow Metrics**: Total latency, total cost, agents involved

## Best Practices

1. **Use SLMs for structured tasks**: Data extraction, classification, routing
2. **Use LLMs for creative tasks**: Response generation, content creation, negotiation
3. **Set clear escalation criteria**: Define when to escalate from SLM to LLM
4. **Monitor costs**: Track which agents are most expensive
5. **Optimize routing**: Improve coordinator prompts based on metrics

## Troubleshooting

### Models not found
```bash
ollama pull qwen2.5:3b
ollama pull llama3.2:latest
```

### Connection refused
Ensure Ollama is running:
```bash
ollama serve
```

### Slow performance
- Use smaller SLM models for faster routing
- Adjust timeout settings in config.py
- Consider caching for repeated queries

## Contributing

Feel free to:
- Add new specialized agents
- Improve routing logic
- Enhance visualization
- Add test cases
- Optimize performance

## License

MIT License - feel free to use and modify for your projects!

## Learn More

This multi-agent architecture mirrors real-world agentic systems at companies like:
- Anthropic (Claude)
- OpenAI (GPT agents)
- Google (Bard/Gemini agents)

The heterogeneous approach (mixing SLM and LLM agents) provides the best balance of cost, speed, and quality for production systems.
