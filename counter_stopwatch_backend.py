"""
Counter and Stopwatch Backend Module
Handles counter operations and stopwatch timing
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class CounterManager:
    """Manages counter operations"""
    
    def __init__(self, data_file: str = 'data/counters.json'):
        self.data_file = data_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create data file if it doesn't exist"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({}, f)
    
    def create_counter(self, name: str = 'Counter', initial_value: int = 0, step: int = 1) -> Dict:
        """
        Create a new counter
        
        Args:
            name: Counter name
            initial_value: Initial counter value
            step: Step size for increment/decrement
            
        Returns:
            Dictionary containing counter details
        """
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        
        counter_id = str(len(counters) + 1)
        counter = {
            'id': counter_id,
            'name': name,
            'value': initial_value,
            'step': step,
            'created_at': datetime.now().isoformat()
        }
        counters[counter_id] = counter
        
        with open(self.data_file, 'w') as f:
            json.dump(counters, f, indent=2)
        
        return counter
    
    def get_counters(self) -> List[Dict]:
        """Get all counters"""
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        return list(counters.values())
    
    def get_counter(self, counter_id: str) -> Optional[Dict]:
        """Get a specific counter by ID"""
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        return counters.get(counter_id)
    
    def increment(self, counter_id: str, amount: int = None) -> Optional[Dict]:
        """
        Increment a counter
        
        Args:
            counter_id: ID of the counter to increment
            amount: Amount to increment by (uses counter's step if not provided)
            
        Returns:
            Updated counter or None if not found
        """
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        
        if counter_id in counters:
            increment_amount = amount if amount is not None else counters[counter_id]['step']
            counters[counter_id]['value'] += increment_amount
            
            with open(self.data_file, 'w') as f:
                json.dump(counters, f, indent=2)
            
            return counters[counter_id]
        return None
    
    def decrement(self, counter_id: str, amount: int = None) -> Optional[Dict]:
        """
        Decrement a counter
        
        Args:
            counter_id: ID of the counter to decrement
            amount: Amount to decrement by (uses counter's step if not provided)
            
        Returns:
            Updated counter or None if not found
        """
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        
        if counter_id in counters:
            decrement_amount = amount if amount is not None else counters[counter_id]['step']
            counters[counter_id]['value'] -= decrement_amount
            
            with open(self.data_file, 'w') as f:
                json.dump(counters, f, indent=2)
            
            return counters[counter_id]
        return None
    
    def reset(self, counter_id: str) -> Optional[Dict]:
        """
        Reset a counter to 0
        
        Args:
            counter_id: ID of the counter to reset
            
        Returns:
            Updated counter or None if not found
        """
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        
        if counter_id in counters:
            counters[counter_id]['value'] = 0
            
            with open(self.data_file, 'w') as f:
                json.dump(counters, f, indent=2)
            
            return counters[counter_id]
        return None
    
    def delete_counter(self, counter_id: str) -> bool:
        """Delete a counter"""
        with open(self.data_file, 'r') as f:
            counters = json.load(f)
        
        if counter_id in counters:
            del counters[counter_id]
            with open(self.data_file, 'w') as f:
                json.dump(counters, f, indent=2)
            return True
        return False


class StopwatchManager:
    """Manages stopwatch sessions"""
    
    def __init__(self, data_file: str = 'data/stopwatches.json'):
        self.data_file = data_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create data file if it doesn't exist"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({}, f)
    
    def start_stopwatch(self, label: str = 'Stopwatch') -> Dict:
        """
        Start a new stopwatch session
        
        Args:
            label: Label for the stopwatch session
            
        Returns:
            Dictionary containing stopwatch session details
        """
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        session_id = str(len(stopwatches) + 1)
        now = datetime.now().isoformat()
        session = {
            'id': session_id,
            'label': label,
            'started_at': now,
            'stopped_at': None,
            'paused_at': None,
            'paused_duration': 0,
            'is_running': True
        }
        stopwatches[session_id] = session
        
        with open(self.data_file, 'w') as f:
            json.dump(stopwatches, f, indent=2)
        
        return session
    
    def get_elapsed_time(self, session_id: str) -> Optional[float]:
        """
        Get elapsed time in seconds for a stopwatch session
        
        Args:
            session_id: ID of the stopwatch session
            
        Returns:
            Elapsed time in seconds or None if not found
        """
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        if session_id not in stopwatches:
            return None
        
        session = stopwatches[session_id]
        start_time = datetime.fromisoformat(session['started_at'])
        
        if session['stopped_at']:
            end_time = datetime.fromisoformat(session['stopped_at'])
            elapsed = (end_time - start_time).total_seconds()
        else:
            elapsed = (datetime.now() - start_time).total_seconds()
        
        elapsed -= session['paused_duration']
        return max(0, elapsed)
    
    def pause_stopwatch(self, session_id: str) -> Optional[Dict]:
        """Pause a running stopwatch"""
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        if session_id in stopwatches:
            stopwatches[session_id]['is_running'] = False
            stopwatches[session_id]['paused_at'] = datetime.now().isoformat()
            
            with open(self.data_file, 'w') as f:
                json.dump(stopwatches, f, indent=2)
            
            return stopwatches[session_id]
        return None
    
    def resume_stopwatch(self, session_id: str) -> Optional[Dict]:
        """Resume a paused stopwatch"""
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        if session_id in stopwatches:
            if stopwatches[session_id]['paused_at']:
                pause_time = datetime.fromisoformat(stopwatches[session_id]['paused_at'])
                resume_time = datetime.now()
                pause_duration = (resume_time - pause_time).total_seconds()
                stopwatches[session_id]['paused_duration'] += pause_duration
            
            stopwatches[session_id]['is_running'] = True
            stopwatches[session_id]['paused_at'] = None
            
            with open(self.data_file, 'w') as f:
                json.dump(stopwatches, f, indent=2)
            
            return stopwatches[session_id]
        return None
    
    def stop_stopwatch(self, session_id: str) -> Optional[Dict]:
        """Stop a stopwatch"""
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        if session_id in stopwatches:
            stopwatches[session_id]['is_running'] = False
            stopwatches[session_id]['stopped_at'] = datetime.now().isoformat()
            
            with open(self.data_file, 'w') as f:
                json.dump(stopwatches, f, indent=2)
            
            return stopwatches[session_id]
        return None
    
    def reset_stopwatch(self, session_id: str) -> Optional[Dict]:
        """Reset a stopwatch"""
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        if session_id in stopwatches:
            now = datetime.now().isoformat()
            stopwatches[session_id]['started_at'] = now
            stopwatches[session_id]['stopped_at'] = None
            stopwatches[session_id]['paused_at'] = None
            stopwatches[session_id]['paused_duration'] = 0
            stopwatches[session_id]['is_running'] = True
            
            with open(self.data_file, 'w') as f:
                json.dump(stopwatches, f, indent=2)
            
            return stopwatches[session_id]
        return None
    
    def get_stopwatches(self) -> List[Dict]:
        """Get all stopwatch sessions"""
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        return list(stopwatches.values())
    
    def delete_stopwatch(self, session_id: str) -> bool:
        """Delete a stopwatch session"""
        with open(self.data_file, 'r') as f:
            stopwatches = json.load(f)
        
        if session_id in stopwatches:
            del stopwatches[session_id]
            with open(self.data_file, 'w') as f:
                json.dump(stopwatches, f, indent=2)
            return True
        return False
