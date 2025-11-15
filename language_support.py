"""
Language support for English and Tamil
"""
from typing import Dict

class LanguageSupport:
    """Handles multi-language support (English and Tamil)"""
    
    def __init__(self, language: str = "en"):
        self.language = language
        self.translations = self._load_translations()
    
    def _load_translations(self) -> Dict[str, Dict[str, str]]:
        """Load translations for different languages"""
        return {
            "en": {
                "greeting": "Hello! How can I help you today?",
                "goodbye": "Goodbye! Have a great day!",
                "command_not_understood": "I'm sorry, I didn't understand that command.",
                "task_completed": "Task completed successfully!",
                "error": "An error occurred",
                "notes": "Notes",
                "todos": "To-Do List",
                "search": "Search",
                "no_results": "No results found",
                "help": "Available commands:\n- Search YouTube: 'youtube search [query]'\n- Search Google: 'google search [query]'\n- Play Spotify: 'spotify play [song]'\n- Send Email: 'send email to [email] subject [subject] body [body]'\n- Send WhatsApp: 'whatsapp send [phone] [message]'\n- Add Note: 'add note [title] [content]'\n- Add Todo: 'add todo [task]'\n- Show Notes: 'show notes'\n- Show Todos: 'show todos'"
            },
            "ta": {
                "greeting": "வணக்கம்! இன்று நான் உங்களுக்கு எவ்வாறு உதவ முடியும்?",
                "goodbye": "விடைபெறுகிறேன்! நல்ல நாள்!",
                "command_not_understood": "மன்னிக்கவும், அந்த கட்டளையை நான் புரிந்து கொள்ளவில்லை.",
                "task_completed": "பணி வெற்றிகரமாக முடிக்கப்பட்டது!",
                "error": "ஒரு பிழை ஏற்பட்டது",
                "notes": "குறிப்புகள்",
                "todos": "செய்ய வேண்டிய பட்டியல்",
                "search": "தேடல்",
                "no_results": "முடிவுகள் எதுவும் கிடைக்கவில்லை",
                "help": "கிடைக்கும் கட்டளைகள்:\n- YouTube தேடல்: 'youtube search [query]'\n- Google தேடல்: 'google search [query]'\n- Spotify இசை: 'spotify play [song]'\n- மின்னஞ்சல் அனுப்ப: 'send email to [email] subject [subject] body [body]'\n- WhatsApp அனுப்ப: 'whatsapp send [phone] [message]'\n- குறிப்பு சேர்: 'add note [title] [content]'\n- செய்ய வேண்டியவை சேர்: 'add todo [task]'\n- குறிப்புகள் காட்டு: 'show notes'\n- செய்ய வேண்டியவை காட்டு: 'show todos'"
            }
        }
    
    def set_language(self, language: str):
        """Set the current language"""
        if language in ["en", "ta"]:
            self.language = language
            return f"Language set to {language}"
        return "Unsupported language. Use 'en' or 'ta'"
    
    def translate(self, key: str) -> str:
        """Get translation for a key"""
        return self.translations.get(self.language, self.translations["en"]).get(
            key, 
            self.translations["en"].get(key, key)
        )
    
    def detect_language(self, text: str) -> str:
        """Simple language detection (basic implementation)"""
        # Check for Tamil characters (Tamil Unicode range)
        tamil_chars = any('\u0B80' <= char <= '\u0BFF' for char in text)
        if tamil_chars:
            return "ta"
        return "en"
    
    def get_response(self, key: str) -> str:
        """Get localized response"""
        return self.translate(key)

