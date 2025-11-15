"""
Main entry point for the AI Assistant
"""
from ai_assistant import AIAssistant
import config

def main():
    """Main function to start the AI Assistant"""
    print("=" * 50)
    print("AI Assistant - Multi-Language Task Manager")
    print("=" * 50)
    
    # Initialize assistant with default language
    assistant = AIAssistant(language=config.DEFAULT_LANGUAGE)
    
    # Start the assistant
    assistant.run()

if __name__ == "__main__":
    main()

