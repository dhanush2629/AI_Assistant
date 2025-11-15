# AI Assistant - Multi-Language Task Manager

A comprehensive Python-based AI assistant that can perform various tasks using public APIs and manage text features like notes and to-do lists. Supports both English and Tamil languages.

## Features

### Task Management
- **YouTube Search**: Search and open YouTube videos
- **Google Search**: Search Google and open results in browser
- **Spotify Integration**: Search and play songs on Spotify
- **Email Sending**: Send emails via SMTP
- **WhatsApp Messaging**: Send WhatsApp messages (requires WhatsApp Web)

### Text Features
- **Notes Management**: Create, view, search, and delete notes
- **To-Do Lists**: Create, view, complete, and delete tasks
- **Persistent Storage**: All notes and todos are saved in JSON files

### Language Support
- **English (en)**: Full support
- **Tamil (ta)**: Full support with Tamil translations
- **Auto-detection**: Automatically detects language from input

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables** (optional):
   - Copy `.env.example` to `.env`
   - Fill in your API keys and credentials:
     ```env
     OPENAI_API_KEY=your_key_here
     SPOTIFY_CLIENT_ID=your_client_id
     SPOTIFY_CLIENT_SECRET=your_client_secret
     EMAIL_ADDRESS=your_email@gmail.com
     EMAIL_PASSWORD=your_app_password
     ```

4. **Get API Credentials** (if needed):
   - **Spotify**: Create an app at [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - **Gmail**: Use App Password for Gmail (enable 2FA first)

## Usage

### Web Interface (Recommended)

Start the web server:
```bash
python app.py
```

Then open your browser and go to: `http://127.0.0.1:5000`

### Command Line Interface

Run the assistant:
```bash
python main.py
```

### Example Commands

#### YouTube
- `youtube search python tutorial`
- `youtube play music`

#### Google Search
- `google search artificial intelligence`
- `google open machine learning`

#### Spotify
- `spotify play shape of you`
- `spotify search ed sheeran`

#### Email
- `send email to friend@example.com subject Hello body This is a test email`

#### WhatsApp
- `whatsapp send +1234567890 Hello from AI Assistant`
- `whatsapp send instant +1234567890 Quick message`

#### Notes
- `add note Meeting Notes Discussed project timeline`
- `show notes`
- `search notes meeting`
- `delete note 1`

#### To-Dos
- `add todo Complete project documentation`
- `show todos`
- `complete todo 1`
- `delete todo 1`

#### Language
- `language en` - Switch to English
- `language ta` - Switch to Tamil

#### Other
- `help` - Show available commands
- `exit` - Quit the assistant

## Project Structure

```
.
├── main.py                 # Main entry point
├── ai_assistant.py         # Core AI assistant class
├── api_integrations.py     # API integrations (YouTube, Google, Spotify, Email, WhatsApp)
├── text_manager.py         # Notes and todo management
├── language_support.py     # Multi-language support
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── notes.json            # Notes storage (auto-created)
└── todos.json            # Todos storage (auto-created)
```

## Dependencies

- `requests` - HTTP requests
- `python-dotenv` - Environment variable management
- `googlesearch-python` - Google search integration
- `youtube-search-python` - YouTube search
- `spotipy` - Spotify API client
- `pywhatkit` - WhatsApp automation
- `nltk` - Natural language processing
- `colorama` - Terminal colors
- `pyttsx3` - Text-to-speech (optional)
- `speechrecognition` - Speech recognition (optional)

## Notes

- **WhatsApp**: Requires WhatsApp Web to be logged in on your default browser
- **Email**: Gmail users need to use App Passwords (not regular password)
- **Spotify**: Requires Spotify Developer account and app credentials
- **Language Detection**: Basic implementation - detects Tamil if Tamil characters are present

## Future Enhancements

- Voice input/output support
- Machine learning for better command understanding
- Integration with more APIs
- Web interface
- Mobile app
- Advanced NLP for better command parsing
- Integration with OpenAI for smarter responses

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Support

For issues or questions, please open an issue on the repository.

