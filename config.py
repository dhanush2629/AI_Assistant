"""
Configuration file for the AI Assistant
"""
import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# API Keys (set these in .env file)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "")
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS", "")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")

# Language settings
DEFAULT_LANGUAGE = "en"  # 'en' for English, 'ta' for Tamil
SUPPORTED_LANGUAGES = ["en", "ta"]

# File paths
NOTES_FILE = "notes.json"
TODOS_FILE = "todos.json"

# Assistant settings
ASSISTANT_NAME = "AI Assistant"
MAX_SEARCH_RESULTS = 5

