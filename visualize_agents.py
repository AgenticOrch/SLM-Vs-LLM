"""
Visualization Tool for Multi-Agent Workflows
"""
import json
import matplotlib.pyplot as plt
import networkx as nx
from main_multi_agent import MultiAgentEmailSystem, load_sample_emails

def visualize_workflow(workflow: dict):
    """Create a visual representation of the agent workflow"""

    G = nx.DiGraph()

    # Add nodes for each agent involved
    for i, step in enumerate(workflow['steps']):
        agent = step['agent']
        latency = step.get('latency', 0)
        cost = step.get('cost', 0)

        label = f"{agent}\n{latency:.2f}s\n${cost:.4f}"
        G.add_node(agent, label=label, pos=(i, 0))

    # Add edges showing workflow
    agents = [step['agent'] for step in workflow['steps']]
    for i in range(len(agents) - 1):
        G.add_edge(agents[i], agents[i+1])

    # Draw
    pos = nx.spring_layout(G)
    plt.figure(figsize=(12, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightblue',
            node_size=3000, font_size=10, arrows=True)

    plt.title(f"Workflow: {workflow['subject']}")
    plt.tight_layout()
    plt.savefig(f"workflow_{workflow['email_id']}.png")
    print(f"✅ Saved workflow_{workflow['email_id']}.png")
    plt.close()

def create_agent_usage_chart(system_stats: dict):
    """Create chart showing agent usage distribution"""

    agent_stats = system_stats['agent_stats']

    agents = []
    tasks = []
    costs = []

    for agent_name, stats in agent_stats.items():
        if stats['tasks_processed'] > 0:
            agents.append(agent_name)
            tasks.append(stats['tasks_processed'])
            costs.append(stats['total_cost'])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Task distribution
    ax1.bar(agents, tasks, color='steelblue')
    ax1.set_title('Tasks per Agent')
    ax1.set_ylabel('Number of Tasks')
    ax1.tick_params(axis='x', rotation=45)

    # Cost distribution
    colors = ['green' if c == 0 else 'purple' for c in costs]
    ax2.bar(agents, costs, color=colors)
    ax2.set_title('Cost per Agent')
    ax2.set_ylabel('Total Cost ($)')
    ax2.tick_params(axis='x', rotation=45)

    plt.tight_layout()
    plt.savefig('agent_distribution.png')
    print("✅ Saved agent_distribution.png")
    plt.close()

def create_routing_pie_chart(system_stats: dict):
    """Create pie chart of routing decisions"""

    routing = system_stats.get('coordinator_routing', {})
    agent_dist = routing.get('agent_distribution', {})

    if not agent_dist:
        return

    plt.figure(figsize=(8, 8))
    plt.pie(agent_dist.values(), labels=agent_dist.keys(), autopct='%1.1f%%',
            startangle=90, colors=plt.cm.Set3.colors)
    plt.title('Agent Routing Distribution')
    plt.tight_layout()
    plt.savefig('routing_distribution.png')
    print("✅ Saved routing_distribution.png")
    plt.close()

def create_latency_comparison(system_stats: dict):
    """Create latency comparison chart"""

    agent_stats = system_stats['agent_stats']

    agents = []
    latencies = []

    for agent_name, stats in agent_stats.items():
        if stats['tasks_processed'] > 0:
            agents.append(agent_name)
            latencies.append(stats['avg_latency'])

    plt.figure(figsize=(10, 6))
    bars = plt.bar(agents, latencies, color='coral')

    # Highlight SLM vs LLM
    slm_agents = ['Coordinator', 'Triage', 'Calendar', 'Expense']
    for i, agent in enumerate(agents):
        if agent in slm_agents:
            bars[i].set_color('lightgreen')
        else:
            bars[i].set_color('salmon')

    plt.title('Average Latency by Agent')
    plt.ylabel('Latency (seconds)')
    plt.xticks(rotation=45)
    plt.legend(['SLM Agent', 'LLM Agent'])
    plt.tight_layout()
    plt.savefig('latency_comparison.png')
    print("✅ Saved latency_comparison.png")
    plt.close()

def main():
    """Run visualization examples"""

    print("\n📊 Multi-Agent System Visualization Tool")
    print("="*70)

    system = MultiAgentEmailSystem()
    emails = load_sample_emails()

    print("\nProcessing emails for visualization...")

    # Process first few emails without user input
    for i, email in enumerate(emails[:3], 1):
        print(f"\nProcessing email {i}/{3}...")
        workflow = system.process_email(email)
        visualize_workflow(workflow)

    # Create comprehensive charts
    print("\nGenerating analysis charts...")
    stats = system.get_system_stats()
    create_agent_usage_chart(stats)
    create_routing_pie_chart(stats)
    create_latency_comparison(stats)

    print("\n" + "="*70)
    print("✅ Visualization complete!")
    print("="*70)
    print("\nGenerated files:")
    print("  - workflow_email_001.png")
    print("  - workflow_email_002.png")
    print("  - workflow_email_003.png")
    print("  - agent_distribution.png")
    print("  - routing_distribution.png")
    print("  - latency_comparison.png")
    print("\nOpen these files to see the multi-agent system in action!")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
