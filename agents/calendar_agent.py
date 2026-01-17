"""
Calendar Agent - Handles meeting scheduling and calendar operations
"""
from agents.base_agent import BaseAgent
from models.slm_handler import SLMHandler
import json
from datetime import datetime, timedelta
from typing import Dict

class CalendarAgent(BaseAgent):
    """
    Handles meeting scheduling and calendar operations
    Uses SLM for structured extraction
    """

    def __init__(self):
        super().__init__("Calendar", SLMHandler(), "Scheduling")

    def can_handle(self, task: Dict) -> bool:
        """Handles calendar-related tasks"""
        return task.get('agent_type') == 'calendar'

    def process(self, task: Dict) -> Dict:
        """Extract meeting details and create calendar event"""

        email_text = task.get('email_body', '')

        schema = {
            "meeting_type": "string (standup/review/planning/social/other)",
            "proposed_dates": ["list of date strings in YYYY-MM-DD format"],
            "proposed_times": ["list of time strings in HH:MM format"],
            "duration_minutes": "number",
            "attendees": ["list of email addresses or names"],
            "location": "string (physical location or video link)",
            "agenda_items": ["list of topics to discuss"],
            "is_recurring": "boolean",
            "recurrence_pattern": "string (daily/weekly/monthly if is_recurring)",
            "urgency": "string (routine/important/urgent)"
        }

        result = self.model.extract_structured_data(email_text, schema)
        self.log_metrics(result)

        # Generate calendar event structure
        if result.get('parsed_data'):
            calendar_event = self._create_calendar_event(result['parsed_data'])
            result['calendar_event'] = calendar_event
            result['action'] = 'create_calendar_event'

        result['agent'] = self.name
        result['task_id'] = self.create_task_id()

        return result

    def _create_calendar_event(self, meeting_data: Dict) -> Dict:
        """Transform extracted data into calendar event format"""

        # Safely get first item from lists, defaulting to fallback if empty
        proposed_dates = meeting_data.get('proposed_dates', [])
        start_time = proposed_dates[0] if proposed_dates else None

        agenda_items = meeting_data.get('agenda_items', [])
        first_agenda = agenda_items[0] if agenda_items else 'Discussion'

        # This would integrate with actual calendar API (Google Calendar, Outlook, etc.)
        return {
            "title": f"{meeting_data.get('meeting_type', 'Meeting')} - {first_agenda}",
            "start_time": start_time,
            "duration": meeting_data.get('duration_minutes', 30),
            "attendees": meeting_data.get('attendees', []),
            "location": meeting_data.get('location', 'TBD'),
            "description": f"Agenda: {', '.join(agenda_items)}",
            "is_recurring": meeting_data.get('is_recurring', False)
        }
