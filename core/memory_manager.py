"""
Memory Manager - Persistent memory and context for JARVIS
"""

import json
import os
from datetime import datetime
from pathlib import Path

MEMORY_FILE = "data/memory/memory.json"
REMINDERS_FILE = "data/memory/reminders.json"
CONVERSATIONS_FILE = "data/memory/conversations.json"

class MemoryManager:
    """Manage JARVIS's persistent memory and learning"""
    
    def __init__(self):
        """Initialize memory manager"""
        self.memory_dir = Path("data/memory")
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        
        self.memory_file = self.memory_dir / "memory.json"
        self.reminders_file = self.memory_dir / "reminders.json"
        self.conversation_file = self.memory_dir / "conversations.json"
        
        # Load existing memory
        self.memory = self._load_json(self.memory_file, {})
        self.reminders = self._load_json(self.reminders_file, [])
        self.conversations = self._load_json(self.conversation_file, [])
    
    def _load_json(self, filepath, default):
        """Load JSON file"""
        try:
            if filepath.exists():
                with open(filepath, 'r') as f:
                    return json.load(f)
        except:
            pass
        return default
    
    def _save_json(self, filepath, data):
        """Save JSON file"""
        try:
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving to {filepath}: {e}")
    
    def store(self, key, value=None):
        """
        Store information in memory
        
        Args:
            key: Information key or full text
            value: Value to store (optional)
        """
        if value:
            self.memory[key] = {
                'value': value,
                'timestamp': datetime.now().isoformat()
            }
        else:
            # Store as text with timestamp
            timestamp = datetime.now().isoformat()
            if 'notes' not in self.memory:
                self.memory['notes'] = []
            self.memory['notes'].append({
                'text': key,
                'timestamp': timestamp
            })
        
        self._save_json(self.memory_file, self.memory)
    
    def recall(self, key):
        """
        Recall information from memory
        
        Args:
            key: What to recall
        
        Returns:
            str: Recalled information
        """
        # Check direct key match
        if key in self.memory:
            data = self.memory[key]
            if isinstance(data, dict) and 'value' in data:
                return data['value']
            return str(data)
        
        # Search in notes
        if 'notes' in self.memory:
            for note in self.memory['notes']:
                if key.lower() in note['text'].lower():
                    return note['text']
        
        return None
    
    def add_reminder(self, reminder_text, due_date=None):
        """
        Add a reminder
        
        Args:
            reminder_text: Reminder text
            due_date: Optional due date
        """
        reminder = {
            'text': reminder_text,
            'created': datetime.now().isoformat(),
            'due_date': due_date,
            'completed': False
        }
        
        self.reminders.append(reminder)
        self._save_json(self.reminders_file, self.reminders)
    
    def get_reminders(self, include_completed=False):
        """
        Get all reminders
        
        Args:
            include_completed: Include completed reminders
        
        Returns:
            list: List of reminders
        """
        if include_completed:
            return self.reminders
        else:
            return [r for r in self.reminders if not r.get('completed', False)]
    
    def log_conversation(self, user_input, jarvis_response):
        """
        Log conversation for learning
        
        Args:
            user_input: User's message
            jarvis_response: JARVIS's response
        """
        conversation = {
            'timestamp': datetime.now().isoformat(),
            'user': user_input,
            'jarvis': jarvis_response
        }
        
        self.conversations.append(conversation)
        
        # Keep only last 1000 conversations
        if len(self.conversations) > 1000:
            self.conversations = self.conversations[-1000:]
        
        self._save_json(self.conversation_file, self.conversations)


# Legacy functions for backward compatibility
def get_memory():
    """Loads the memory from the JSON file."""
    try:
        os.makedirs("data/memory", exist_ok=True)
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_memory(data):
    """Saves the memory to the JSON file."""
    os.makedirs("data/memory", exist_ok=True)
    with open(MEMORY_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def remember(key: str, value: str):
    """Saves a key-value pair to memory."""
    memory = get_memory()
    memory[key.lower()] = value
    save_memory(memory)

def recall(key: str) -> str:
    """Recalls a value from memory based on a key."""
    memory = get_memory()
    return memory.get(key.lower(), f"I don't have any information stored for '{key}'.")