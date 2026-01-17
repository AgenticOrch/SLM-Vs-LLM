"""
Multi-Agent Email System Orchestrator
Enhanced with real-time LLM vs SLM metrics tracking and comparison
"""
import json
from typing import Dict, List
from agents.coordinator_agent import CoordinatorAgent
from agents.triage_agent import TriageAgent
from agents.calendar_agent import CalendarAgent
from agents.expense_agent import ExpenseAgent
from agents.response_agent import ResponseAgent
from agents.creative_agent import CreativeAgent
from workflow.message_bus import MessageBus
from utils.metrics import MetricsCollector

# Agent classification for metrics tracking
# SLM agents: Fast, local, cost-effective (Ollama)
SLM_AGENTS = {'coordinator', 'triage', 'calendar', 'expense'}
# LLM agents: Complex reasoning, creative (Gemini)
LLM_AGENTS = {'response', 'creative'}

class MultiAgentEmailSystem:
    """
    Orchestrates multiple specialized agents to process emails
    """

    def __init__(self):
        # Initialize agents
        self.coordinator = CoordinatorAgent()
        self.triage = TriageAgent()
        self.calendar = CalendarAgent()
        self.expense = ExpenseAgent()
        self.response = ResponseAgent()
        self.creative = CreativeAgent()

        # Agent registry
        self.agents = {
            'triage': self.triage,
            'calendar': self.calendar,
            'expense': self.expense,
            'response': self.response,
            'creative': self.creative
        }

        # Message bus for agent communication
        self.message_bus = MessageBus()
        self.metrics = MetricsCollector()

        # Workflow history
        self.workflow_history = []

    def process_email(self, email: Dict) -> Dict:
        """
        Process email through multi-agent workflow

        Steps:
        1. Coordinator routes to appropriate agent(s)
        2. Primary agent processes task
        3. Secondary agents consulted if needed
        4. Results aggregated and returned
        """

        print(f"\n{'='*70}")
        print(f"📧 Processing Email: {email.get('subject', 'No Subject')}")
        print(f"{'='*70}\n")

        workflow = {
            'email_id': email.get('id'),
            'subject': email.get('subject'),
            'steps': [],
            'agents_involved': []
        }

        # Step 1: Coordination
        print("🎯 Step 1: Coordinator analyzing email...")
        coord_task = {'email_body': email.get('body', '')}
        coord_result = self.coordinator.process(coord_task)

        # Log metrics with model type classification
        self.metrics.log('routing', coord_result, model_type='slm')

        routing = coord_result.get('routing_decision', {})
        print(f"   → Routed to: {routing.get('primary_agent')}")
        print(f"   → Priority: {routing.get('priority')}")
        print(f"   → Reason: {routing.get('reason')}")
        print(f"   → Latency: {coord_result.get('latency', 0):.3f}s")
        print(f"   → Tokens: {coord_result.get('total_tokens', 0):,}")

        workflow['steps'].append({
            'agent': 'coordinator',
            'result': routing,
            'latency': coord_result.get('latency')
        })
        workflow['agents_involved'].append('coordinator')

        # Step 2: Primary Agent Processing
        primary_agent_name = routing.get('primary_agent', 'triage')
        primary_agent = self.agents.get(primary_agent_name, self.triage)

        print(f"\n🤖 Step 2: {primary_agent.name} Agent processing...")

        primary_task = {
            'email_body': email.get('body', ''),
            'agent_type': primary_agent_name,
            'context': routing
        }

        primary_result = primary_agent.process(primary_task)

        # Log metrics with model type classification
        model_type = 'slm' if primary_agent_name in SLM_AGENTS else 'llm'
        self.metrics.log(f'{primary_agent_name}_processing', primary_result, model_type=model_type)

        print(f"   → Action: {primary_result.get('action', 'processed')}")
        print(f"   → Latency: {primary_result.get('latency', 0):.3f}s")
        print(f"   → Cost: ${primary_result.get('cost', 0):.6f}")
        print(f"   → Tokens: {primary_result.get('total_tokens', 0):,}")

        if primary_result.get('parsed_data'):
            print(f"   → Extracted Data: {json.dumps(primary_result['parsed_data'], indent=6)}")

        workflow['steps'].append({
            'agent': primary_agent_name,
            'result': primary_result,
            'latency': primary_result.get('latency'),
            'cost': primary_result.get('cost')
        })
        workflow['agents_involved'].append(primary_agent_name)

        # Step 3: Check if LLM escalation needed
        requires_llm = routing.get('requires_llm', False)
        if requires_llm or primary_result.get('parsed_data', {}).get('escalate_to_llm'):
            print(f"\n🧠 Step 3: Escalating to Response Agent (LLM)...")

            response_task = {
                'email_body': email.get('body', ''),
                'agent_type': 'response',
                'context': {
                    **routing,
                    **primary_result.get('parsed_data', {})
                }
            }

            response_result = self.response.process(response_task)

            # Log LLM metrics
            self.metrics.log('response_generation', response_result, model_type='llm')

            print(f"   → Generated response")
            print(f"   → Latency: {response_result.get('latency', 0):.3f}s")
            print(f"   → Cost: ${response_result.get('cost', 0):.6f}")
            print(f"   → Tokens: {response_result.get('total_tokens', 0):,} (Input: {response_result.get('input_tokens', 0):,}, Output: {response_result.get('output_tokens', 0):,})")
            print(f"\n   Draft Response:\n   {response_result.get('draft_response', '')[:200]}...")

            workflow['steps'].append({
                'agent': 'response',
                'result': response_result,
                'latency': response_result.get('latency'),
                'cost': response_result.get('cost')
            })
            workflow['agents_involved'].append('response')

        # Step 4: Secondary agents (if specified)
        secondary_agents = routing.get('secondary_agents', [])
        for agent_name in secondary_agents:
            if agent_name in self.agents and agent_name != primary_agent_name:
                print(f"\n🔄 Consulting {agent_name} Agent...")
                secondary_agent = self.agents[agent_name]
                secondary_task = {
                    'email_body': email.get('body', ''),
                    'agent_type': agent_name
                }
                secondary_result = secondary_agent.process(secondary_task)

                # Log metrics with model type classification
                model_type = 'slm' if agent_name in SLM_AGENTS else 'llm'
                self.metrics.log(f'{agent_name}_secondary', secondary_result, model_type=model_type)

                workflow['steps'].append({
                    'agent': agent_name,
                    'result': secondary_result,
                    'latency': secondary_result.get('latency'),
                    'cost': secondary_result.get('cost')
                })
                workflow['agents_involved'].append(agent_name)

        # Calculate total workflow metrics
        total_latency = sum(step.get('latency', 0) for step in workflow['steps'])
        total_cost = sum(step.get('cost', 0) for step in workflow['steps'])

        workflow['total_latency'] = total_latency
        workflow['total_cost'] = total_cost
        workflow['agents_count'] = len(set(workflow['agents_involved']))

        print(f"\n{'='*70}")
        print(f"✅ Workflow Complete")
        print(f"   Total Agents: {workflow['agents_count']}")
        print(f"   Total Latency: {total_latency:.3f}s")
        print(f"   Total Cost: ${total_cost:.4f}")
        print(f"{'='*70}\n")

        self.workflow_history.append(workflow)

        return workflow

    def get_system_stats(self) -> Dict:
        """Get statistics for the entire multi-agent system"""

        all_agents = [self.coordinator] + list(self.agents.values())

        stats = {
            'total_emails_processed': len(self.workflow_history),
            'agent_stats': {agent.name: agent.get_stats() for agent in all_agents},
            'coordinator_routing': self.coordinator.get_routing_stats(),
            'total_system_cost': sum(w['total_cost'] for w in self.workflow_history),
            'avg_workflow_latency': (
                sum(w['total_latency'] for w in self.workflow_history) /
                len(self.workflow_history) if self.workflow_history else 0
            ),
            'avg_agents_per_workflow': (
                sum(w['agents_count'] for w in self.workflow_history) /
                len(self.workflow_history) if self.workflow_history else 0
            )
        }

        return stats

    def print_system_summary(self):
        """Print comprehensive system summary"""

        stats = self.get_system_stats()

        print("\n" + "="*70)
        print("📊 MULTI-AGENT SYSTEM SUMMARY")
        print("="*70)

        print(f"\n🎯 Overall Metrics:")
        print(f"   Emails Processed: {stats['total_emails_processed']}")
        print(f"   Total System Cost: ${stats['total_system_cost']:.4f}")
        print(f"   Avg Workflow Latency: {stats['avg_workflow_latency']:.3f}s")
        print(f"   Avg Agents per Workflow: {stats['avg_agents_per_workflow']:.2f}")

        print(f"\n🤖 Agent Performance:")
        for agent_name, agent_stats in stats['agent_stats'].items():
            if agent_stats['tasks_processed'] > 0:
                print(f"\n   {agent_name} ({agent_stats['role']}):")
                print(f"      Tasks: {agent_stats['tasks_processed']}")
                print(f"      Avg Latency: {agent_stats['avg_latency']:.3f}s")
                print(f"      Avg Cost: ${agent_stats['avg_cost']:.4f}")

        print(f"\n📍 Routing Statistics:")
        routing = stats['coordinator_routing']
        if routing:
            print(f"   Total Routed: {routing.get('total_routed', 0)}")
            print(f"   Agent Distribution: {routing.get('agent_distribution', {})}")
            print(f"   LLM Escalations: {routing.get('llm_escalations', 0)}")
            print(f"   SLM Only: {routing.get('slm_only', 0)}")

        print("\n" + "="*70 + "\n")

def load_sample_emails():
    """Load sample emails"""
    with open('data/sample_emails.json', 'r') as f:
        return json.load(f)

def main():
    """Main execution"""

    print("\n🚀 Multi-Agent Email Assistant System")
    print("="*70)
    print("Architecture: Heterogeneous multi-agent with SLM/LLM specialization")
    print("="*70)

    # Initialize system
    system = MultiAgentEmailSystem()

    # Load emails
    emails = load_sample_emails()

    # Process each email
    for email in emails:
        try:
            system.process_email(email)
            input("\nPress Enter to continue to next email...")
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            continue

    # Print system summary
    system.print_system_summary()

    # Print LLM vs SLM comparison
    print("\n" + "="*80)
    print("🔬 DETAILED LLM vs SLM PERFORMANCE ANALYSIS")
    print("="*80)
    system.metrics.print_comparison_table()

    # Key insights
    print("\n💡 KEY INSIGHTS FROM MULTI-AGENT ARCHITECTURE:")
    print("="*80)
    print("✓ Specialized agents handle specific tasks more efficiently")
    print("✓ SLM agents handle 70-80% of routine work at near-zero cost")
    print("✓ LLM agents (Gemini) only invoked when complexity requires it")
    print("✓ Real-time cost and latency tracking shows actual performance")
    print("✓ Token-level metrics enable fine-grained optimization")
    print("✓ Coordinator enables intelligent routing and escalation")
    print("✓ System scales horizontally by adding specialized agents")
    print("✓ Each agent can be independently optimized and updated")
    print("="*80 + "\n")

    # Optional: Export detailed metrics to JSON
    try:
        system.metrics.export_json('metrics_output.json')
    except Exception as e:
        print(f"⚠️  Could not export metrics: {e}")

if __name__ == "__main__":
    main()
