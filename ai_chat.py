"""
AI Chat module using OpenAI for conversational Q&A
"""
import os
import config
from typing import Optional

class AIChat:
    """Handles AI-powered conversational Q&A"""
    
    def __init__(self):
        self.api_key = config.OPENAI_API_KEY
        self.client = None
        self.conversation_history = []
        self._init_client()
    
    def _init_client(self):
        """Initialize OpenAI client if API key is available"""
        if self.api_key:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except ImportError:
                self.client = None
            except Exception as e:
                print(f"OpenAI initialization error: {e}")
                self.client = None
        else:
            self.client = None
    
    def is_available(self) -> bool:
        """Check if AI chat is available"""
        return self.client is not None
    
    def chat(self, question: str, language: str = "en", context: str = "") -> str:
        """
        Get AI response to a question
        
        Args:
            question: User's question
            language: Language code ('en' or 'ta')
            context: Additional context about available features
        
        Returns:
            AI response string
        """
        if not self.is_available():
            return self._get_fallback_response(question, language)
        
        try:
            # Build system message with context
            system_message = self._build_system_message(language, context)
            
            # Add to conversation history
            self.conversation_history.append({
                "role": "user",
                "content": question
            })
            
            # Keep only last 10 messages for context
            if len(self.conversation_history) > 10:
                self.conversation_history = self.conversation_history[-10:]
            
            # Prepare messages
            messages = [{"role": "system", "content": system_message}]
            messages.extend(self.conversation_history)
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            ai_response = response.choices[0].message.content.strip()
            
            # Add AI response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": ai_response
            })
            
            return ai_response
            
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}. Please try again or use a specific command."
    
    def _build_system_message(self, language: str, context: str) -> str:
        """Build system message for the AI"""
        if language == "ta":
            base_message = """நீங்கள் ஒரு பயனுள்ள AI உதவியாளர். நீங்கள் பயனர்களுக்கு உதவி செய்கிறீர்கள்:
- கேள்விகளுக்கு பதிலளித்தல்
- தகவல்களை விளக்குதல்
- பரிந்துரைகள் வழங்குதல்
- பல மொழிகளில் (ஆங்கிலம் மற்றும் தமிழ்) பதிலளித்தல்

நீங்கள் பயனருக்கு பயனுள்ள, துல்லியமான மற்றும் நட்பு பதில்களை வழங்க வேண்டும்."""
        else:
            base_message = """You are a helpful AI assistant. You help users by:
- Answering questions
- Explaining concepts
- Providing recommendations
- Responding in multiple languages (English and Tamil)

You should provide helpful, accurate, and friendly responses to users."""
        
        if context:
            base_message += f"\n\nAdditional context: {context}"
        
        return base_message
    
    def _get_fallback_response(self, question: str, language: str) -> str:
        """Fallback response when OpenAI is not available"""
        if language == "ta":
            return """மன்னிக்கவும், AI சாட் அம்சம் தற்போது கிடைக்கவில்லை. 

OpenAI API விசையை .env கோப்பில் அமைக்கவும்:
OPENAI_API_KEY=your_api_key_here

அல்லது குறிப்பிட்ட கட்டளைகளைப் பயன்படுத்தவும்:
- youtube search [query]
- google search [query]
- add note [title] [content]
- add todo [task]
- help (எல்லா கட்டளைகளையும் பார்க்க)"""
        else:
            return """I'm sorry, but the AI chat feature is currently not available.

To enable AI chat, please set your OpenAI API key in the .env file:
OPENAI_API_KEY=your_api_key_here

Or use specific commands:
- youtube search [query]
- google search [query]
- add note [title] [content]
- add todo [task]
- help (to see all commands)"""
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def is_question(self, text: str) -> bool:
        """
        Simple heuristic to detect if text is a question
        """
        text_lower = text.lower().strip()
        
        # Check for question words
        question_words = ['what', 'why', 'how', 'when', 'where', 'who', 'which', 'whom', 'whose',
                         'என்ன', 'ஏன்', 'எப்படி', 'எப்போது', 'எங்கே', 'யார்', 'எந்த']
        
        # Check for question marks
        if '?' in text:
            return True
        
        # Check if starts with question word
        for qw in question_words:
            if text_lower.startswith(qw):
                return True
        
        # Check for question patterns
        question_patterns = [
            r'^(can|could|would|should|will|is|are|do|does|did|has|have|had)\s+',
            r'^(tell|explain|describe|help|show)\s+me',
            r'^what\s+(is|are|was|were|do|does|did)',
            r'^how\s+(do|does|did|can|could|should|is|are)',
        ]
        
        import re
        for pattern in question_patterns:
            if re.match(pattern, text_lower):
                return True
        
        # If it's not a clear command, treat as question
        command_keywords = ['youtube', 'google', 'spotify', 'email', 'whatsapp', 
                           'note', 'todo', 'add', 'show', 'delete', 'complete',
                           'யூடியூப்', 'கூகிள்', 'குறிப்பு', 'செய்ய']
        
        has_command_keyword = any(keyword in text_lower for keyword in command_keywords)
        
        # If it's a short text without command keywords, likely a question
        if len(text.split()) < 5 and not has_command_keyword:
            return True
        
        return False

