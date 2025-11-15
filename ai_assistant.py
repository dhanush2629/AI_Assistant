"""
Main AI Assistant class that coordinates all features
"""
import re
from typing import Optional, Dict, List
from text_manager import TextManager
from api_integrations import APIIntegrations
from language_support import LanguageSupport
from ai_chat import AIChat
import config

class AIAssistant:
    """Main AI Assistant class"""
    
    def __init__(self, language: str = "en"):
        self.text_manager = TextManager(config.NOTES_FILE, config.TODOS_FILE)
        self.api_integrations = APIIntegrations()
        self.language_support = LanguageSupport(language)
        self.ai_chat = AIChat()
        self.running = True
    
    def process_command(self, command: str) -> str:
        """Process user command and return response"""
        if not command.strip():
            return self.language_support.get_response("command_not_understood")
        
        command_lower = command.lower().strip()
        
        # Auto-detect language
        detected_lang = self.language_support.detect_language(command)
        if detected_lang != self.language_support.language:
            self.language_support.set_language(detected_lang)
        
        # Exit commands
        if command_lower in ["exit", "quit", "bye", "goodbye", "விடைபெறுகிறேன்"]:
            self.running = False
            return self.language_support.get_response("goodbye")
        
        # Help command
        if command_lower in ["help", "உதவி"]:
            return self.language_support.get_response("help")
        
        # Language switching
        if command_lower.startswith("language ") or command_lower.startswith("lang "):
            lang = command_lower.split()[-1]
            return self.language_support.set_language(lang)
        
        # YouTube commands
        if "youtube" in command_lower or "யூடியூப்" in command:
            return self._handle_youtube(command)
        
        # Google search commands
        if "google" in command_lower or "கூகிள்" in command:
            return self._handle_google(command)
        
        # Spotify commands
        if "spotify" in command_lower or "ஸ்பாடிஃபை" in command:
            return self._handle_spotify(command)
        
        # Email commands
        if "email" in command_lower or "மின்னஞ்சல்" in command:
            return self._handle_email(command)
        
        # WhatsApp commands
        if "whatsapp" in command_lower or "வாட்ஸ்அப்" in command:
            return self._handle_whatsapp(command)
        
        # Notes commands
        if "note" in command_lower or "குறிப்பு" in command:
            return self._handle_notes(command)
        
        # Todo commands
        if "todo" in command_lower or "செய்ய" in command:
            return self._handle_todos(command)
        
        # Clear chat history
        if command_lower in ["clear", "clear chat", "reset", "புதிதாக"]:
            self.ai_chat.clear_history()
            return "Chat history cleared!" if self.language_support.language == "en" else "அரட்டை வரலாறு அழிக்கப்பட்டது!"
        
        # Check if it's a question - route to AI chat
        if self.ai_chat.is_question(command):
            context = self._get_context_for_ai()
            return self.ai_chat.chat(command, self.language_support.language, context)
        
        # If not a clear command or question, try AI chat as fallback
        context = self._get_context_for_ai()
        ai_response = self.ai_chat.chat(command, self.language_support.language, context)
        return ai_response
    
    def _get_context_for_ai(self) -> str:
        """Get context about available features for AI"""
        context = "The user has access to these features: "
        context += "YouTube search, Google search, Spotify, Email, WhatsApp, Notes, and Todos. "
        context += "You can suggest using these features when appropriate."
        return context
    
    def _handle_youtube(self, command: str) -> str:
        """Handle YouTube-related commands"""
        if "search" in command.lower():
            # Extract search query
            query = re.sub(r"(youtube|search|யூடியூப்|தேடல்)", "", command, flags=re.IGNORECASE).strip()
            if not query:
                return "Please provide a search query for YouTube"
            videos = self.api_integrations.search_youtube(query, limit=5)
            if videos and "error" not in videos[0]:
                result = "YouTube Search Results:\n"
                result += "=" * 60 + "\n"
                for i, video in enumerate(videos, 1):
                    result += f"\n{i}. {video.get('title', 'N/A')}\n"
                    result += f"   Channel: {video.get('channel', 'N/A')}\n"
                    result += f"   Duration: {video.get('duration', 'N/A')}\n"
                    result += f"   Views: {video.get('views', 'N/A')}\n"
                    result += f"   Link: {video.get('url', 'N/A')}\n"
                    if i == 1:  # Auto-open first result
                        try:
                            import webbrowser
                            webbrowser.open(video.get('url', ''))
                            result += f"   [Opening first result in browser...]\n"
                        except:
                            pass
                    result += "\n"
                return result
            return videos[0].get("error", "No results found") if videos else "No results found"
        else:
            # Open video
            query = re.sub(r"(youtube|play|open|யூடியூப்)", "", command, flags=re.IGNORECASE).strip()
            if not query:
                return "Please provide a video name or query"
            return self.api_integrations.open_youtube_video(query)
    
    def _handle_google(self, command: str) -> str:
        """Handle Google search commands"""
        query = re.sub(r"(google|search|கூகிள்|தேடல்)", "", command, flags=re.IGNORECASE).strip()
        if not query:
            return "Please provide a search query for Google"
        
        # Always open in browser for better experience, but also show results
        results = self.api_integrations.search_google(query, num_results=5)
        if results:
            result = "Google Search Results:\n"
            result += "=" * 60 + "\n"
            result += f"Query: {query}\n"
            result += "\nTop Results:\n"
            opened_first = False
            for i, url_data in enumerate(results, 1):
                url = url_data.get('url', 'N/A')
                is_search_page = url_data.get('is_search_page', False)
                if is_search_page:
                    result += f"\n{i}. [Google Search Page] {url}\n"
                else:
                    result += f"\n{i}. {url}\n"
                if i == 1 and not opened_first:  # Auto-open first result
                    try:
                        import webbrowser
                        webbrowser.open(url)
                        result += "   [Opening in browser...]\n"
                        opened_first = True
                    except:
                        pass
            result += "\n" + "=" * 60 + "\n"
            if not opened_first:
                # Also open the general Google search page
                self.api_integrations.open_google_search(query)
                result += "Google search page opened in browser.\n"
            return result
        else:
            # Fallback: just open Google search page
            return self.api_integrations.open_google_search(query)
    
    def _handle_spotify(self, command: str) -> str:
        """Handle Spotify commands"""
        if "play" in command.lower() or "open" in command.lower():
            query = re.sub(r"(spotify|play|open|ஸ்பாடிஃபை)", "", command, flags=re.IGNORECASE).strip()
            if not query:
                return "Please provide a song name or artist"
            return self.api_integrations.play_spotify(query)
        elif "search" in command.lower():
            query = re.sub(r"(spotify|search|ஸ்பாடிஃபை|தேடல்)", "", command, flags=re.IGNORECASE).strip()
            if not query:
                return "Please provide a search query for Spotify"
            tracks = self.api_integrations.search_spotify(query, limit=5)
            if tracks and "error" not in tracks[0]:
                result = "Spotify Search Results:\n"
                result += "=" * 60 + "\n"
                for i, track in enumerate(tracks, 1):
                    result += f"\n{i}. {track.get('name', 'N/A')} by {track.get('artist', 'N/A')}\n"
                    result += f"   Album: {track.get('album', 'N/A')}\n"
                    result += f"   Link: {track.get('url', 'N/A')}\n"
                    if i == 1:  # Auto-open first result
                        try:
                            import webbrowser
                            if track.get('url'):
                                webbrowser.open(track.get('url'))
                                result += f"   [Opening first result in browser...]\n"
                        except:
                            pass
                    result += "\n"
                return result
            return tracks[0].get("error", "No results found") if tracks else "No results found"
        else:
            query = re.sub(r"spotify", "", command, flags=re.IGNORECASE).strip()
            return self.api_integrations.play_spotify(query)
    
    def _handle_email(self, command: str) -> str:
        """Handle email commands"""
        # Pattern: send email to [email] subject [subject] body [body]
        to_match = re.search(r"to\s+([\w\.-]+@[\w\.-]+\.\w+)", command, re.IGNORECASE)
        subject_match = re.search(r"subject\s+(.+?)(?:\s+body|$)", command, re.IGNORECASE)
        body_match = re.search(r"body\s+(.+)$", command, re.IGNORECASE)
        
        if not to_match:
            return "Please provide recipient email: 'send email to [email] subject [subject] body [body]'"
        
        to_email = to_match.group(1)
        subject = subject_match.group(1).strip() if subject_match else "No Subject"
        body = body_match.group(1).strip() if body_match else "No content"
        
        return self.api_integrations.send_email(to_email, subject, body)
    
    def _handle_whatsapp(self, command: str) -> str:
        """Handle WhatsApp commands"""
        # Pattern: whatsapp send [phone] [message]
        send_match = re.search(r"send\s+(\+?\d+)\s+(.+)", command, re.IGNORECASE)
        if send_match:
            phone = send_match.group(1)
            message = send_match.group(2)
            if "instant" in command.lower():
                return self.api_integrations.send_whatsapp_instant(phone, message)
            else:
                return self.api_integrations.send_whatsapp_message(phone, message)
        return "Please provide phone number and message: 'whatsapp send [phone] [message]'"
    
    def _handle_notes(self, command: str) -> str:
        """Handle notes commands"""
        if "add" in command.lower() or "create" in command.lower():
            # Extract title and content
            parts = re.split(r"(add|create|note|குறிப்பு)", command, flags=re.IGNORECASE)
            content_parts = [p.strip() for p in parts if p.strip() and p.lower() not in ["add", "create", "note", "குறிப்பு"]]
            if len(content_parts) >= 2:
                title = content_parts[0]
                content = " ".join(content_parts[1:])
                return self.text_manager.add_note(title, content)
            elif len(content_parts) == 1:
                return self.text_manager.add_note("Untitled", content_parts[0])
            else:
                return "Please provide note title and content"
        
        elif "show" in command.lower() or "list" in command.lower() or "get" in command.lower():
            notes = self.text_manager.get_notes()
            if not notes:
                return "No notes found"
            result = f"{self.language_support.get_response('notes')}:\n"
            for note in notes:
                result += f"\nID: {note.get('id')}\n"
                result += f"Title: {note.get('title')}\n"
                result += f"Content: {note.get('content')}\n"
                result += f"Created: {note.get('created_at')}\n"
            return result
        
        elif "search" in command.lower():
            query = re.sub(r"(search|note|குறிப்பு|தேடல்)", "", command, flags=re.IGNORECASE).strip()
            if not query:
                return "Please provide a search query"
            notes = self.text_manager.search_notes(query)
            if not notes:
                return "No notes found"
            result = "Search Results:\n"
            for note in notes:
                result += f"\nID: {note.get('id')}\n"
                result += f"Title: {note.get('title')}\n"
                result += f"Content: {note.get('content')}\n"
            return result
        
        elif "delete" in command.lower() or "remove" in command.lower():
            id_match = re.search(r"\d+", command)
            if id_match:
                note_id = int(id_match.group())
                return self.text_manager.delete_note(note_id)
            return "Please provide note ID to delete"
        
        return "Note command not recognized. Use 'add note', 'show notes', 'search notes', or 'delete note [id]'"
    
    def _handle_todos(self, command: str) -> str:
        """Handle todo commands"""
        if "add" in command.lower() or "create" in command.lower():
            parts = re.split(r"(add|create|todo|செய்ய)", command, flags=re.IGNORECASE)
            content_parts = [p.strip() for p in parts if p.strip() and p.lower() not in ["add", "create", "todo", "செய்ய"]]
            if content_parts:
                task = " ".join(content_parts)
                priority = "high" if "high" in command.lower() else "low" if "low" in command.lower() else "medium"
                return self.text_manager.add_todo(task, priority)
            return "Please provide a task description"
        
        elif "show" in command.lower() or "list" in command.lower() or "get" in command.lower():
            show_all = "all" in command.lower() or "completed" in command.lower()
            todos = self.text_manager.get_todos(show_completed=show_all)
            if not todos:
                return "No todos found"
            result = f"{self.language_support.get_response('todos')}:\n"
            for todo in todos:
                status = "[X]" if todo.get("completed") else "[ ]"
                result += f"\n{status} ID: {todo.get('id')} - {todo.get('task')}\n"
                result += f"   Priority: {todo.get('priority')}\n"
                if todo.get("completed"):
                    result += f"   Completed: {todo.get('completed_at')}\n"
            return result
        
        elif "complete" in command.lower() or "done" in command.lower() or "finish" in command.lower():
            id_match = re.search(r"\d+", command)
            if id_match:
                todo_id = int(id_match.group())
                return self.text_manager.complete_todo(todo_id)
            return "Please provide todo ID to complete"
        
        elif "delete" in command.lower() or "remove" in command.lower():
            id_match = re.search(r"\d+", command)
            if id_match:
                todo_id = int(id_match.group())
                return self.text_manager.delete_todo(todo_id)
            return "Please provide todo ID to delete"
        
        return "Todo command not recognized. Use 'add todo', 'show todos', 'complete todo [id]', or 'delete todo [id]'"
    
    def run(self):
        """Main run loop"""
        print(f"\n{self.language_support.get_response('greeting')}\n")
        print(f"Language: {self.language_support.language.upper()}")
        print("Type 'help' for available commands or 'exit' to quit.\n")
        
        while self.running:
            try:
                user_input = input("You: ").strip()
                if user_input:
                    response = self.process_command(user_input)
                    print(f"\nAssistant: {response}\n")
            except KeyboardInterrupt:
                print(f"\n\n{self.language_support.get_response('goodbye')}")
                break
            except Exception as e:
                print(f"\nError: {str(e)}\n")

