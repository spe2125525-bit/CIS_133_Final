"""
Notepad Backend Module
Handles note creation, retrieval, updating, and deletion
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class NoteManager:
    """Manages note operations"""
    
    def __init__(self, data_file: str = 'data/notes.json'):
        self.data_file = data_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create data file if it doesn't exist"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({}, f)
    
    def create_note(self, title: str = 'Untitled', content: str = '') -> Dict:
        """
        Create a new note
        
        Args:
            title: Note title
            content: Note content
            
        Returns:
            Dictionary containing note details
        """
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        
        note_id = str(len(notes) + 1)
        now = datetime.now().isoformat()
        note = {
            'id': note_id,
            'title': title,
            'content': content,
            'created_at': now,
            'updated_at': now
        }
        notes[note_id] = note
        
        with open(self.data_file, 'w') as f:
            json.dump(notes, f, indent=2)
        
        return note
    
    def get_notes(self) -> List[Dict]:
        """Get all notes"""
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        return list(notes.values())
    
    def get_note(self, note_id: str) -> Optional[Dict]:
        """Get a specific note by ID"""
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        return notes.get(note_id)
    
    def update_note(self, note_id: str, title: str = None, content: str = None) -> Optional[Dict]:
        """
        Update a note
        
        Args:
            note_id: ID of the note to update
            title: New title (optional)
            content: New content (optional)
            
        Returns:
            Updated note dictionary or None if not found
        """
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        
        if note_id in notes:
            if title is not None:
                notes[note_id]['title'] = title
            if content is not None:
                notes[note_id]['content'] = content
            
            notes[note_id]['updated_at'] = datetime.now().isoformat()
            
            with open(self.data_file, 'w') as f:
                json.dump(notes, f, indent=2)
            
            return notes[note_id]
        return None
    
    def delete_note(self, note_id: str) -> bool:
        """
        Delete a note
        
        Args:
            note_id: ID of the note to delete
            
        Returns:
            True if deleted, False if not found
        """
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        
        if note_id in notes:
            del notes[note_id]
            with open(self.data_file, 'w') as f:
                json.dump(notes, f, indent=2)
            return True
        return False
    
    def search_notes(self, query: str) -> List[Dict]:
        """
        Search notes by title or content
        
        Args:
            query: Search query
            
        Returns:
            List of matching notes
        """
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        
        query = query.lower()
        results = []
        for note in notes.values():
            if query in note['title'].lower() or query in note['content'].lower():
                results.append(note)
        
        return results
    
    def get_recent_notes(self, limit: int = 10) -> List[Dict]:
        """Get recent notes ordered by update time"""
        with open(self.data_file, 'r') as f:
            notes = json.load(f)
        
        sorted_notes = sorted(notes.values(), key=lambda n: n['updated_at'], reverse=True)
        return sorted_notes[:limit]
