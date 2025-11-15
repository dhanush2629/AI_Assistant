"""
Text management features: Notes and To-Do Lists
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class TextManager:
    """Manages notes and to-do lists"""
    
    def __init__(self, notes_file: str = "notes.json", todos_file: str = "todos.json"):
        self.notes_file = notes_file
        self.todos_file = todos_file
        self._ensure_files_exist()
    
    def _ensure_files_exist(self):
        """Create JSON files if they don't exist"""
        if not os.path.exists(self.notes_file):
            with open(self.notes_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
        if not os.path.exists(self.todos_file):
            with open(self.todos_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
    
    def _load_notes(self) -> List[Dict]:
        """Load notes from file"""
        try:
            with open(self.notes_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_notes(self, notes: List[Dict]):
        """Save notes to file"""
        with open(self.notes_file, 'w', encoding='utf-8') as f:
            json.dump(notes, f, indent=2, ensure_ascii=False)
    
    def _load_todos(self) -> List[Dict]:
        """Load todos from file"""
        try:
            with open(self.todos_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_todos(self, todos: List[Dict]):
        """Save todos to file"""
        with open(self.todos_file, 'w', encoding='utf-8') as f:
            json.dump(todos, f, indent=2, ensure_ascii=False)
    
    # Notes Management
    def add_note(self, title: str, content: str) -> str:
        """Add a new note"""
        notes = self._load_notes()
        note = {
            "id": len(notes) + 1,
            "title": title,
            "content": content,
            "created_at": datetime.now().isoformat()
        }
        notes.append(note)
        self._save_notes(notes)
        return f"Note '{title}' added successfully!"
    
    def get_notes(self) -> List[Dict]:
        """Get all notes"""
        return self._load_notes()
    
    def get_note(self, note_id: int) -> Optional[Dict]:
        """Get a specific note by ID"""
        notes = self._load_notes()
        for note in notes:
            if note.get("id") == note_id:
                return note
        return None
    
    def delete_note(self, note_id: int) -> str:
        """Delete a note by ID"""
        notes = self._load_notes()
        notes = [n for n in notes if n.get("id") != note_id]
        self._save_notes(notes)
        return f"Note {note_id} deleted successfully!"
    
    def search_notes(self, query: str) -> List[Dict]:
        """Search notes by title or content"""
        notes = self._load_notes()
        query_lower = query.lower()
        return [
            note for note in notes
            if query_lower in note.get("title", "").lower() or
               query_lower in note.get("content", "").lower()
        ]
    
    # To-Do Management
    def add_todo(self, task: str, priority: str = "medium") -> str:
        """Add a new to-do item"""
        todos = self._load_todos()
        todo = {
            "id": len(todos) + 1,
            "task": task,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().isoformat()
        }
        todos.append(todo)
        self._save_todos(todos)
        return f"To-do '{task}' added successfully!"
    
    def get_todos(self, show_completed: bool = False) -> List[Dict]:
        """Get all to-dos, optionally filter completed ones"""
        todos = self._load_todos()
        if not show_completed:
            return [t for t in todos if not t.get("completed", False)]
        return todos
    
    def complete_todo(self, todo_id: int) -> str:
        """Mark a to-do as completed"""
        todos = self._load_todos()
        for todo in todos:
            if todo.get("id") == todo_id:
                todo["completed"] = True
                todo["completed_at"] = datetime.now().isoformat()
                self._save_todos(todos)
                return f"To-do {todo_id} marked as completed!"
        return f"To-do {todo_id} not found!"
    
    def delete_todo(self, todo_id: int) -> str:
        """Delete a to-do by ID"""
        todos = self._load_todos()
        todos = [t for t in todos if t.get("id") != todo_id]
        self._save_todos(todos)
        return f"To-do {todo_id} deleted successfully!"

