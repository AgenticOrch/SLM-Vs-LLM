"""
Expense Agent - Processes expense reports and financial data
"""
from agents.base_agent import BaseAgent
from models.slm_handler import SLMHandler
from config import EXPENSE_AUTO_APPROVE_THRESHOLD
import json
from typing import Dict

class ExpenseAgent(BaseAgent):
    """
    Processes expense reports and financial data
    Uses SLM for precise numerical extraction
    """

    def __init__(self):
        super().__init__("Expense", SLMHandler(), "Financial Processing")
        self.approval_threshold = EXPENSE_AUTO_APPROVE_THRESHOLD

    def can_handle(self, task: Dict) -> bool:
        """Handles expense-related tasks"""
        return task.get('agent_type') == 'expense'

    def process(self, task: Dict) -> Dict:
        """Extract and validate expense information"""

        email_text = task.get('email_body', '')

        schema = {
            "total_amount": "number",
            "currency": "string (USD/EUR/GBP/etc)",
            "expense_items": [
                {
                    "description": "string",
                    "amount": "number",
                    "category": "string (travel/meals/accommodation/other)",
                    "date": "string (YYYY-MM-DD)"
                }
            ],
            "purpose": "string",
            "requester": "string",
            "has_receipts": "boolean",
            "expense_period": "string",
            "department": "string",
            "requires_manager_approval": "boolean"
        }

        result = self.model.extract_structured_data(email_text, schema)
        self.log_metrics(result)

        # Add expense processing logic
        if result.get('parsed_data'):
            expense_data = result['parsed_data']

            # Validate total matches sum of items
            validation = self._validate_expense(expense_data)
            result['validation'] = validation

            # Determine approval workflow
            total = self._parse_amount(expense_data.get('total_amount', 0))
            if total < self.approval_threshold and validation['is_valid']:
                result['action'] = 'auto_approve'
                result['approval_status'] = 'approved'
            else:
                result['action'] = 'forward_to_manager'
                result['approval_status'] = 'pending'

        result['agent'] = self.name
        result['task_id'] = self.create_task_id()

        return result

    def _parse_amount(self, value) -> float:
        """Parse amount value that might be string or number"""
        if isinstance(value, (int, float)):
            return float(value)
        if isinstance(value, str):
            # Remove currency symbols and commas
            cleaned = value.replace('$', '').replace(',', '').replace('€', '').replace('£', '').strip()
            try:
                return float(cleaned)
            except ValueError:
                return 0.0
        return 0.0

    def _validate_expense(self, expense_data: Dict) -> Dict:
        """Validate expense report data"""

        total = self._parse_amount(expense_data.get('total_amount', 0))
        items = expense_data.get('expense_items', [])

        calculated_total = sum(self._parse_amount(item.get('amount', 0)) for item in items)
        difference = abs(total - calculated_total)

        return {
            "is_valid": difference < 0.01,  # Allow 1 cent rounding difference
            "declared_total": total,
            "calculated_total": calculated_total,
            "difference": difference,
            "has_receipts": expense_data.get('has_receipts', False),
            "item_count": len(items)
        }
