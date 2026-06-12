from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
CORS(app)

# Data storage files
DATA_DIR = 'data'
ALARMS_FILE = os.path.join(DATA_DIR, 'alarms.json')
CALENDAR_FILE = os.path.join(DATA_DIR, 'calendar.json')
NOTES_FILE = os.path.join(DATA_DIR, 'notes.json')
COUNTERS_FILE = os.path.join(DATA_DIR, 'counters.json')

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# Initialize data files
def init_data_files():
    for file_path in [ALARMS_FILE, CALENDAR_FILE, NOTES_FILE, COUNTERS_FILE]:
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                json.dump({}, f)

init_data_files()

# ==================== ALARM & CALENDAR ====================

@app.route('/api/alarms', methods=['GET'])
def get_alarms():
    """Get all alarms"""
    with open(ALARMS_FILE, 'r') as f:
        alarms = json.load(f)
    return jsonify(list(alarms.values())), 200

@app.route('/api/alarms', methods=['POST'])
def create_alarm():
    """Create a new alarm"""
    data = request.json
    with open(ALARMS_FILE, 'r') as f:
        alarms = json.load(f)
    
    alarm_id = str(len(alarms) + 1)
    alarm = {
        'id': alarm_id,
        'time': data.get('time'),
        'label': data.get('label', 'Alarm'),
        'enabled': data.get('enabled', True),
        'created_at': datetime.now().isoformat()
    }
    alarms[alarm_id] = alarm
    
    with open(ALARMS_FILE, 'w') as f:
        json.dump(alarms, f)
    
    return jsonify(alarm), 201

@app.route('/api/alarms/<alarm_id>', methods=['DELETE'])
def delete_alarm(alarm_id):
    """Delete an alarm"""
    with open(ALARMS_FILE, 'r') as f:
        alarms = json.load(f)
    
    if alarm_id in alarms:
        del alarms[alarm_id]
        with open(ALARMS_FILE, 'w') as f:
            json.dump(alarms, f)
        return jsonify({'message': 'Alarm deleted'}), 200
    
    return jsonify({'error': 'Alarm not found'}), 404

@app.route('/api/calendar/events', methods=['GET'])
def get_events():
    """Get all calendar events"""
    with open(CALENDAR_FILE, 'r') as f:
        events = json.load(f)
    return jsonify(list(events.values())), 200

@app.route('/api/calendar/events', methods=['POST'])
def create_event():
    """Create a new calendar event"""
    data = request.json
    with open(CALENDAR_FILE, 'r') as f:
        events = json.load(f)
    
    event_id = str(len(events) + 1)
    event = {
        'id': event_id,
        'title': data.get('title'),
        'date': data.get('date'),
        'description': data.get('description', ''),
        'created_at': datetime.now().isoformat()
    }
    events[event_id] = event
    
    with open(CALENDAR_FILE, 'w') as f:
        json.dump(events, f)
    
    return jsonify(event), 201

@app.route('/api/calendar/events/<event_id>', methods=['DELETE'])
def delete_event(event_id):
    """Delete a calendar event"""
    with open(CALENDAR_FILE, 'r') as f:
        events = json.load(f)
    
    if event_id in events:
        del events[event_id]
        with open(CALENDAR_FILE, 'w') as f:
            json.dump(events, f)
        return jsonify({'message': 'Event deleted'}), 200
    
    return jsonify({'error': 'Event not found'}), 404

# ==================== NOTEPAD ====================

@app.route('/api/notes', methods=['GET'])
def get_notes():
    """Get all notes"""
    with open(NOTES_FILE, 'r') as f:
        notes = json.load(f)
    return jsonify(list(notes.values())), 200

@app.route('/api/notes', methods=['POST'])
def create_note():
    """Create a new note"""
    data = request.json
    with open(NOTES_FILE, 'r') as f:
        notes = json.load(f)
    
    note_id = str(len(notes) + 1)
    note = {
        'id': note_id,
        'title': data.get('title', 'Untitled'),
        'content': data.get('content', ''),
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    notes[note_id] = note
    
    with open(NOTES_FILE, 'w') as f:
        json.dump(notes, f)
    
    return jsonify(note), 201

@app.route('/api/notes/<note_id>', methods=['GET'])
def get_note(note_id):
    """Get a specific note"""
    with open(NOTES_FILE, 'r') as f:
        notes = json.load(f)
    
    if note_id in notes:
        return jsonify(notes[note_id]), 200
    
    return jsonify({'error': 'Note not found'}), 404

@app.route('/api/notes/<note_id>', methods=['PUT'])
def update_note(note_id):
    """Update a note"""
    data = request.json
    with open(NOTES_FILE, 'r') as f:
        notes = json.load(f)
    
    if note_id in notes:
        notes[note_id]['title'] = data.get('title', notes[note_id]['title'])
        notes[note_id]['content'] = data.get('content', notes[note_id]['content'])
        notes[note_id]['updated_at'] = datetime.now().isoformat()
        
        with open(NOTES_FILE, 'w') as f:
            json.dump(notes, f)
        
        return jsonify(notes[note_id]), 200
    
    return jsonify({'error': 'Note not found'}), 404

@app.route('/api/notes/<note_id>', methods=['DELETE'])
def delete_note(note_id):
    """Delete a note"""
    with open(NOTES_FILE, 'r') as f:
        notes = json.load(f)
    
    if note_id in notes:
        del notes[note_id]
        with open(NOTES_FILE, 'w') as f:
            json.dump(notes, f)
        return jsonify({'message': 'Note deleted'}), 200
    
    return jsonify({'error': 'Note not found'}), 404

# ==================== COUNTER & STOPWATCH ====================

@app.route('/api/counters', methods=['GET'])
def get_counters():
    """Get all counters"""
    with open(COUNTERS_FILE, 'r') as f:
        counters = json.load(f)
    return jsonify(list(counters.values())), 200

@app.route('/api/counters', methods=['POST'])
def create_counter():
    """Create a new counter"""
    data = request.json
    with open(COUNTERS_FILE, 'r') as f:
        counters = json.load(f)
    
    counter_id = str(len(counters) + 1)
    counter = {
        'id': counter_id,
        'name': data.get('name', 'Counter'),
        'value': data.get('value', 0),
        'step': data.get('step', 1),
        'created_at': datetime.now().isoformat()
    }
    counters[counter_id] = counter
    
    with open(COUNTERS_FILE, 'w') as f:
        json.dump(counters, f)
    
    return jsonify(counter), 201

@app.route('/api/counters/<counter_id>/increment', methods=['POST'])
def increment_counter(counter_id):
    """Increment a counter"""
    with open(COUNTERS_FILE, 'r') as f:
        counters = json.load(f)
    
    if counter_id in counters:
        step = request.json.get('step', counters[counter_id]['step']) if request.json else counters[counter_id]['step']
        counters[counter_id]['value'] += step
        
        with open(COUNTERS_FILE, 'w') as f:
            json.dump(counters, f)
        
        return jsonify(counters[counter_id]), 200
    
    return jsonify({'error': 'Counter not found'}), 404

@app.route('/api/counters/<counter_id>/decrement', methods=['POST'])
def decrement_counter(counter_id):
    """Decrement a counter"""
    with open(COUNTERS_FILE, 'r') as f:
        counters = json.load(f)
    
    if counter_id in counters:
        step = request.json.get('step', counters[counter_id]['step']) if request.json else counters[counter_id]['step']
        counters[counter_id]['value'] -= step
        
        with open(COUNTERS_FILE, 'w') as f:
            json.dump(counters, f)
        
        return jsonify(counters[counter_id]), 200
    
    return jsonify({'error': 'Counter not found'}), 404

@app.route('/api/counters/<counter_id>/reset', methods=['POST'])
def reset_counter(counter_id):
    """Reset a counter to 0"""
    with open(COUNTERS_FILE, 'r') as f:
        counters = json.load(f)
    
    if counter_id in counters:
        counters[counter_id]['value'] = 0
        
        with open(COUNTERS_FILE, 'w') as f:
            json.dump(counters, f)
        
        return jsonify(counters[counter_id]), 200
    
    return jsonify({'error': 'Counter not found'}), 404

@app.route('/api/counters/<counter_id>', methods=['DELETE'])
def delete_counter(counter_id):
    """Delete a counter"""
    with open(COUNTERS_FILE, 'r') as f:
        counters = json.load(f)
    
    if counter_id in counters:
        del counters[counter_id]
        with open(COUNTERS_FILE, 'w') as f:
            json.dump(counters, f)
        return jsonify({'message': 'Counter deleted'}), 200
    
    return jsonify({'error': 'Counter not found'}), 404

# ==================== STOPWATCH ====================

@app.route('/api/stopwatch/start', methods=['POST'])
def start_stopwatch():
    """Start a stopwatch session"""
    session = {
        'started_at': datetime.now().isoformat(),
        'elapsed_seconds': 0
    }
    return jsonify(session), 201

@app.route('/api/stopwatch/elapsed', methods=['POST'])
def get_elapsed():
    """Calculate elapsed time since start"""
    data = request.json
    start_time = datetime.fromisoformat(data.get('started_at'))
    elapsed = (datetime.now() - start_time).total_seconds()
    
    return jsonify({'elapsed_seconds': elapsed}), 200

# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
