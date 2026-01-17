# Quick Start Guide - Multi-Agent Email System

Get up and running in 5 minutes! 🚀

## Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running
3. Basic familiarity with command line

## Step-by-Step Setup

### 1. Install Dependencies

```bash
cd /Users/rahul/Desktop/Gen\ AI/AgenticOrch/slmvsllm
pip install -r requirements.txt
```

### 2. Verify Ollama Models

Make sure you have the required models:

```bash
# Check available models
ollama list

# If models are missing, pull them
ollama pull qwen2.5:3b
ollama pull llama3.2:latest
```

### 3. Run the Multi-Agent System

```bash
python main_multi_agent.py
```

You'll see:
- Each email being processed
- Agent routing decisions
- Performance metrics
- Cost analysis

Press **Enter** after each email to continue to the next one.

### 4. Generate Visualizations

```bash
python visualize_agents.py
```

This creates visual charts showing:
- Workflow diagrams for each email
- Agent usage distribution
- Cost analysis
- Latency comparisons

View the generated PNG files to see your multi-agent system in action!

## What Each Script Does

### `main_multi_agent.py`
The main orchestrator that:
1. Loads sample emails from `data/sample_emails.json`
2. Processes each email through the multi-agent workflow
3. Shows detailed metrics and statistics
4. Demonstrates intelligent routing and escalation

**Key Features:**
- Coordinator routes emails to specialized agents
- SLM agents handle routine tasks (fast, cheap)
- LLM agents handle complex tasks (powerful, more expensive)
- Automatic escalation based on complexity

### `visualize_agents.py`
Creates visualizations showing:
- How emails flow through different agents
- Which agents are used most frequently
- Cost distribution across agents
- Performance comparisons (SLM vs LLM)

## Understanding the Output

### During Email Processing

```
======================================================================
📧 Processing Email: Urgent: Client Meeting Tomorrow
======================================================================

🎯 Step 1: Coordinator analyzing email...
   → Routed to: calendar
   → Priority: high
   → Reason: Meeting scheduling request with urgency
   → Latency: 0.892s
```

This shows:
- Which agent will handle the email
- Why it was routed there
- How long routing took

```
🤖 Step 2: Calendar Agent processing...
   → Action: create_calendar_event
   → Latency: 1.234s
   → Cost: $0.0012
   → Extracted Data: {...}
```

This shows:
- What action the agent will take
- Performance metrics
- Structured data extracted

### System Summary

At the end, you'll see:

```
📊 MULTI-AGENT SYSTEM SUMMARY
======================================================================

🎯 Overall Metrics:
   Emails Processed: 10
   Total System Cost: $0.0234
   Avg Workflow Latency: 2.456s
   Avg Agents per Workflow: 2.3

🤖 Agent Performance:
   Coordinator (Orchestration):
      Tasks: 10
      Avg Latency: 0.856s
      Avg Cost: $0.0001

📍 Routing Statistics:
   Total Routed: 10
   Agent Distribution: {'calendar': 3, 'expense': 3, 'triage': 2, 'response': 2}
   LLM Escalations: 2
   SLM Only: 8
```

## Sample Emails Included

The system comes with 10 diverse sample emails:

1. **Meeting Request** → Calendar Agent
2. **Expense Report ($1,500)** → Expense Agent (auto-approved)
3. **Angry Complaint** → Triage → Response Agent (LLM)
4. **Partnership Proposal** → Creative Agent (LLM)
5. **Recurring Meeting** → Calendar Agent
6. **Large Expense ($8,500)** → Expense Agent (needs approval)
7. **Product Inquiry** → Triage Agent
8. **Website Redesign** → Creative Agent
9. **Executive Meeting** → Calendar Agent
10. **Small Expense ($65)** → Expense Agent (auto-approved)

## Key Insights to Observe

### 1. Cost Efficiency
- SLM agents cost ~$0.0001 per task
- LLM agents cost ~$0.001 per task (10x more)
- System uses SLMs for 70-80% of tasks

### 2. Smart Routing
- Simple scheduling → Calendar Agent (SLM)
- Angry complaint → Response Agent (LLM)
- Partnership proposal → Creative Agent (LLM)

### 3. Automatic Escalation
- Expense under $5K → Auto-approved by SLM
- Expense over $5K → Flagged for human review
- Negative sentiment → Escalated to LLM for empathetic response

### 4. Specialization Benefits
- Each agent optimized for specific tasks
- Better accuracy than one-size-fits-all
- Easier to maintain and improve

## Next Steps

### Customize the System

1. **Add Your Own Emails**
   Edit `data/sample_emails.json` with real email examples

2. **Adjust Agent Behavior**
   Modify prompts in individual agent files (e.g., `agents/calendar_agent.py`)

3. **Change Models**
   Edit `config.py` to use different Ollama models

4. **Add New Agents**
   Create a new agent following the pattern in `agents/base_agent.py`

### Experiment

Try changing:
- Expense approval threshold (in `config.py`)
- Routing logic (in `agents/coordinator_agent.py`)
- Agent prompts (in each agent file)

### Monitor Performance

The system tracks:
- Latency per agent
- Cost per agent
- Routing accuracy
- Escalation rates

Use these metrics to optimize your multi-agent system!

## Troubleshooting

### "Connection refused"
Ollama isn't running. Start it:
```bash
ollama serve
```

### "Model not found"
Pull the required models:
```bash
ollama pull qwen2.5:3b
ollama pull llama3.2:latest
```

### Slow performance
- Use a smaller SLM model (e.g., `qwen2.5:1.5b`)
- Reduce sample emails
- Check your system resources

### Import errors
```bash
pip install -r requirements.txt
```

## Architecture Highlights

### Why Multiple Agents?

**Single Agent Approach:**
- ❌ One model tries to do everything
- ❌ Either too expensive (all LLM) or too simple (all SLM)
- ❌ Hard to optimize

**Multi-Agent Approach:**
- ✅ Each agent specialized and optimized
- ✅ Use cheap SLMs for routine work
- ✅ Use powerful LLMs only when needed
- ✅ Easy to add new capabilities

### Agent Roles

```
Coordinator (SLM) → Routes intelligently
    ↓
Triage (SLM) → Classifies and prioritizes
Calendar (SLM) → Extracts meeting details
Expense (SLM) → Validates financial data
    ↓
Response (LLM) → Crafts empathetic responses
Creative (LLM) → Creates strategic content
```

## Learn More

Check out:
- `README.md` - Full documentation
- `agents/` - Individual agent implementations
- `config.py` - System configuration
- `main_multi_agent.py` - Orchestration logic

## Real-World Applications

This architecture is used for:
- Customer service automation
- Email triage and routing
- Financial document processing
- Meeting scheduling assistants
- Content generation pipelines

The same patterns power production systems at leading AI companies!

---

**Happy experimenting!** 🎉

For questions or issues, check the README.md or examine the agent code directly.
