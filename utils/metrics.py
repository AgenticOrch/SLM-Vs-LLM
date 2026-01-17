"""
Metrics Collection and Analysis for Multi-Agent System
Enhanced with LLM vs SLM comparison capabilities
"""
from typing import Dict, List, Optional
from datetime import datetime
import json
from tabulate import tabulate

class MetricsCollector:
    """
    Collect and analyze system metrics with detailed LLM vs SLM comparison

    Reasoning:
    - Separate tracking for SLM and LLM operations enables cost-benefit analysis
    - Token-level granularity (input/output) helps identify optimization opportunities
    - Comparison mode shows real-world performance differences between models
    """

    def __init__(self):
        self.metrics = []
        self.slm_metrics = []  # Metrics for SLM operations
        self.llm_metrics = []  # Metrics for LLM operations

    def log(self, metric_type: str, data: Dict, model_type: Optional[str] = None):
        """
        Log a metric with optional model type classification

        Args:
            metric_type: Type of operation (e.g., 'routing', 'extraction', 'generation')
            data: Metric data including latency, cost, tokens
            model_type: 'slm' or 'llm' for model-specific tracking

        Reasoning:
        - Model type classification enables separate analysis of SLM vs LLM performance
        - Timestamp tracking allows time-series analysis
        """
        metric = {
            'type': metric_type,
            'timestamp': datetime.now().isoformat(),
            'data': data,
            'model_type': model_type
        }

        self.metrics.append(metric)

        # Classify by model type for comparison
        if model_type == 'slm':
            self.slm_metrics.append(metric)
        elif model_type == 'llm':
            self.llm_metrics.append(metric)

    def get_summary(self) -> Dict:
        """
        Get comprehensive summary of all metrics

        Returns:
            Dictionary with overall, SLM, and LLM statistics

        Reasoning:
        - Overall stats show system-wide performance
        - Separate SLM/LLM stats enable direct comparison
        - Token breakdown shows where costs come from
        """
        if not self.metrics:
            return {}

        # Overall metrics
        total_latency = sum(m['data'].get('latency', 0) for m in self.metrics)
        total_cost = sum(m['data'].get('cost', 0) for m in self.metrics)
        total_tokens = sum(m['data'].get('total_tokens', 0) for m in self.metrics)

        summary = {
            'overall': {
                'total_operations': len(self.metrics),
                'total_latency': total_latency,
                'total_cost': total_cost,
                'total_tokens': total_tokens,
                'avg_latency': total_latency / len(self.metrics) if self.metrics else 0,
                'avg_cost': total_cost / len(self.metrics) if self.metrics else 0,
                'avg_tokens': total_tokens / len(self.metrics) if self.metrics else 0
            }
        }

        # SLM-specific metrics
        if self.slm_metrics:
            slm_latency = sum(m['data'].get('latency', 0) for m in self.slm_metrics)
            slm_cost = sum(m['data'].get('cost', 0) for m in self.slm_metrics)
            slm_input_tokens = sum(m['data'].get('input_tokens', 0) for m in self.slm_metrics)
            slm_output_tokens = sum(m['data'].get('output_tokens', 0) for m in self.slm_metrics)
            slm_total_tokens = sum(m['data'].get('total_tokens', 0) for m in self.slm_metrics)

            summary['slm'] = {
                'operations': len(self.slm_metrics),
                'total_latency': slm_latency,
                'avg_latency': slm_latency / len(self.slm_metrics),
                'total_cost': slm_cost,
                'avg_cost': slm_cost / len(self.slm_metrics),
                'input_tokens': slm_input_tokens,
                'output_tokens': slm_output_tokens,
                'total_tokens': slm_total_tokens,
                'avg_tokens': slm_total_tokens / len(self.slm_metrics)
            }

        # LLM-specific metrics
        if self.llm_metrics:
            llm_latency = sum(m['data'].get('latency', 0) for m in self.llm_metrics)
            llm_cost = sum(m['data'].get('cost', 0) for m in self.llm_metrics)
            llm_input_tokens = sum(m['data'].get('input_tokens', 0) for m in self.llm_metrics)
            llm_output_tokens = sum(m['data'].get('output_tokens', 0) for m in self.llm_metrics)
            llm_total_tokens = sum(m['data'].get('total_tokens', 0) for m in self.llm_metrics)

            summary['llm'] = {
                'operations': len(self.llm_metrics),
                'total_latency': llm_latency,
                'avg_latency': llm_latency / len(self.llm_metrics),
                'total_cost': llm_cost,
                'avg_cost': llm_cost / len(self.llm_metrics),
                'input_tokens': llm_input_tokens,
                'output_tokens': llm_output_tokens,
                'total_tokens': llm_total_tokens,
                'avg_tokens': llm_total_tokens / len(self.llm_metrics)
            }

        return summary

    def print_comparison_table(self):
        """
        Print a formatted comparison table of SLM vs LLM performance

        Reasoning:
        - Visual comparison makes performance differences immediately clear
        - Tabular format is easy to read and understand
        - Shows key metrics: latency, cost, tokens
        - Highlights cost/performance tradeoffs

        Reference: Uses tabulate library for pretty table formatting
        """
        summary = self.get_summary()

        if not summary:
            print("No metrics collected yet.")
            return

        print("\n" + "="*80)
        print("📊 LLM vs SLM PERFORMANCE COMPARISON")
        print("="*80)

        # Prepare comparison data
        comparison_data = []

        # Overall row
        overall = summary.get('overall', {})
        comparison_data.append([
            'OVERALL',
            overall.get('total_operations', 0),
            f"{overall.get('avg_latency', 0):.3f}s",
            f"${overall.get('total_cost', 0):.6f}",
            f"{overall.get('total_tokens', 0):,}",
            f"${overall.get('avg_cost', 0):.6f}"
        ])

        # SLM row
        if 'slm' in summary:
            slm = summary['slm']
            comparison_data.append([
                'SLM (Ollama)',
                slm.get('operations', 0),
                f"{slm.get('avg_latency', 0):.3f}s",
                f"${slm.get('total_cost', 0):.6f}",
                f"{slm.get('total_tokens', 0):,}",
                f"${slm.get('avg_cost', 0):.6f}"
            ])

        # LLM row
        if 'llm' in summary:
            llm = summary['llm']
            comparison_data.append([
                'LLM (Gemini)',
                llm.get('operations', 0),
                f"{llm.get('avg_latency', 0):.3f}s",
                f"${llm.get('total_cost', 0):.6f}",
                f"{llm.get('total_tokens', 0):,}",
                f"${llm.get('avg_cost', 0):.6f}"
            ])

        # Print table
        headers = ['Model Type', 'Operations', 'Avg Latency', 'Total Cost', 'Total Tokens', 'Avg Cost']
        print(tabulate(comparison_data, headers=headers, tablefmt='grid'))

        # Print token breakdown if available
        if 'slm' in summary or 'llm' in summary:
            print("\n" + "="*80)
            print("🔢 TOKEN BREAKDOWN (Input vs Output)")
            print("="*80)

            token_data = []
            if 'slm' in summary:
                slm = summary['slm']
                token_data.append([
                    'SLM (Ollama)',
                    f"{slm.get('input_tokens', 0):,}",
                    f"{slm.get('output_tokens', 0):,}",
                    f"{slm.get('total_tokens', 0):,}"
                ])

            if 'llm' in summary:
                llm = summary['llm']
                token_data.append([
                    'LLM (Gemini)',
                    f"{llm.get('input_tokens', 0):,}",
                    f"{llm.get('output_tokens', 0):,}",
                    f"{llm.get('total_tokens', 0):,}"
                ])

            token_headers = ['Model Type', 'Input Tokens', 'Output Tokens', 'Total Tokens']
            print(tabulate(token_data, headers=token_headers, tablefmt='grid'))

        # Cost savings analysis
        if 'slm' in summary and 'llm' in summary:
            slm_cost = summary['slm'].get('total_cost', 0)
            llm_cost = summary['llm'].get('total_cost', 0)
            total_cost = overall.get('total_cost', 0)

            # Calculate what cost would be if all operations used LLM
            slm_ops = summary['slm'].get('operations', 0)
            llm_avg = summary['llm'].get('avg_cost', 0)
            potential_cost_if_all_llm = (slm_ops * llm_avg) + llm_cost

            savings = potential_cost_if_all_llm - total_cost
            savings_percent = (savings / potential_cost_if_all_llm * 100) if potential_cost_if_all_llm > 0 else 0

            print("\n" + "="*80)
            print("💰 COST SAVINGS ANALYSIS")
            print("="*80)
            print(f"Actual Total Cost (Mixed SLM/LLM):        ${total_cost:.6f}")
            print(f"Potential Cost (All LLM):                 ${potential_cost_if_all_llm:.6f}")
            print(f"Cost Savings from Using SLM:              ${savings:.6f}")
            print(f"Savings Percentage:                       {savings_percent:.1f}%")

        print("="*80 + "\n")

    def get_detailed_metrics(self) -> Dict[str, List[Dict]]:
        """
        Get detailed metrics by model type

        Returns:
            Dictionary with 'slm' and 'llm' keys containing lists of metrics

        Reasoning:
        - Enables deep-dive analysis of individual operations
        - Useful for debugging and optimization
        """
        return {
            'slm': self.slm_metrics,
            'llm': self.llm_metrics,
            'all': self.metrics
        }

    def export_json(self, filename: str):
        """
        Export metrics to JSON file

        Args:
            filename: Path to output JSON file

        Reasoning:
        - JSON format enables external analysis (Python, R, Excel)
        - Preserves all metric details for later processing
        """
        export_data = {
            'summary': self.get_summary(),
            'detailed_metrics': self.get_detailed_metrics(),
            'export_time': datetime.now().isoformat()
        }

        with open(filename, 'w') as f:
            json.dump(export_data, f, indent=2)

        print(f"✅ Metrics exported to {filename}")

    def reset(self):
        """Reset all metrics - useful for testing"""
        self.metrics = []
        self.slm_metrics = []
        self.llm_metrics = []
