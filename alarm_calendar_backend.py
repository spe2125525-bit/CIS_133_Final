"""
Alarm and Calendar Backend Module
Handles alarm management and calendar event operations
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class AlarmManager:
    """Manages alarm creation, retrieval, and deletion"""
    
    def __init__(self, data_file: str = 'data/alarms.json'):
        self.data_file = data_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create data file if it doesn't exist"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({}, f)
    
    def add_alarm(self, time: str, label: str = 'Alarm', enabled: bool = True) -> Dict:
        """
        Add a new alarm
        
        Args:
            time: Alarm time in HH:MM format
            label: Label for the alarm
            enabled: Whether the alarm is enabled
            
        Returns:
            Dictionary containing alarm details
        """
        with open(self.data_file, 'r') as f:
            alarms = json.load(f)
        
        alarm_id = str(len(alarms) + 1)
        alarm = {
            'id': alarm_id,
            'time': time,
            'label': label,
            'enabled': enabled,
            'created_at': datetime.now().isoformat()
        }
        alarms[alarm_id] = alarm
        
        with open(self.data_file, 'w') as f:
            json.dump(alarms, f, indent=2)
        
        return alarm
    
    def get_alarms(self) -> List[Dict]:
        """Get all alarms"""
        with open(self.data_file, 'r') as f:
            alarms = json.load(f)
        return list(alarms.values())
    
    def get_alarm(self, alarm_id: str) -> Optional[Dict]:
        """Get a specific alarm by ID"""
        with open(self.data_file, 'r') as f:
            alarms = json.load(f)
        return alarms.get(alarm_id)
    
    def update_alarm(self, alarm_id: str, **kwargs) -> Optional[Dict]:
        """Update an alarm"""
        with open(self.data_file, 'r') as f:
            alarms = json.load(f)
        
        if alarm_id in alarms:
            for key, value in kwargs.items():
                if key in ['time', 'label', 'enabled']:
                    alarms[alarm_id][key] = value
            
            with open(self.data_file, 'w') as f:
                json.dump(alarms, f, indent=2)
            
            return alarms[alarm_id]
        return None
    
    def delete_alarm(self, alarm_id: str) -> bool:
        """Delete an alarm"""
        with open(self.data_file, 'r') as f:
            alarms = json.load(f)
        
        if alarm_id in alarms:
            del alarms[alarm_id]
            with open(self.data_file, 'w') as f:
                json.dump(alarms, f, indent=2)
            return True
        return False


class CalendarManager:
    """Manages calendar events"""
    
    def __init__(self, data_file: str = 'data/calendar.json'):
        self.data_file = data_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create data file if it doesn't exist"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({}, f)
    
    def add_event(self, title: str, date: str, description: str = '') -> Dict:
        """
        Add a new calendar event
        
        Args:
            title: Event title
            date: Event date in YYYY-MM-DD format
            description: Event description
            
        Returns:
            Dictionary containing event details
        """
        with open(self.data_file, 'r') as f:
            events = json.load(f)
        
        event_id = str(len(events) + 1)
        event = {
            'id': event_id,
            'title': title,
            'date': date,
            'description': description,
            'created_at': datetime.now().isoformat()
        }
        events[event_id] = event
        
        with open(self.data_file, 'w') as f:
            json.dump(events, f, indent=2)
        
        return event
    
    def get_events(self) -> List[Dict]:
        """Get all calendar events"""
        with open(self.data_file, 'r') as f:
            events = json.load(f)
        return list(events.values())
    
    def get_events_by_date(self, date: str) -> List[Dict]:
        """Get events for a specific date"""
        with open(self.data_file, 'r') as f:
            events = json.load(f)
        return [e for e in events.values() if e['date'] == date]
    
    def get_event(self, event_id: str) -> Optional[Dict]:
        """Get a specific event by ID"""
        with open(self.data_file, 'r') as f:
            events = json.load(f)
        return events.get(event_id)
    
    def update_event(self, event_id: str, **kwargs) -> Optional[Dict]:
        """Update a calendar event"""
        with open(self.data_file, 'r') as f:
            events = json.load(f)
        
        if event_id in events:
            for key, value in kwargs.items():
                if key in ['title', 'date', 'description']:
                    events[event_id][key] = value
            
            with open(self.data_file, 'w') as f:
                json.dump(events, f, indent=2)
            
            return events[event_id]
        return None
    
    def delete_event(self, event_id: str) -> bool:
        """Delete a calendar event"""
        with open(self.data_file, 'r') as f:
            events = json.load(f)
        
        if event_id in events:
            del events[event_id]
            with open(self.data_file, 'w') as f:
                json.dump(events, f, indent=2)
            return True
        return False
