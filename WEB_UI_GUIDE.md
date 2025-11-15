# Web UI Guide

## Starting the Web Interface

1. **Install Flask** (if not already installed):
   ```bash
   pip install Flask
   ```

2. **Run the web application**:
   ```bash
   python app.py
   ```

3. **Open your browser** and go to:
   ```
   http://127.0.0.1:5000
   ```

## Features

### Web Interface Features:
- ✅ Modern, responsive design
- ✅ Real-time chat interface
- ✅ Language switching (English/Tamil)
- ✅ Quick command buttons
- ✅ Clickable links in responses
- ✅ Auto-scrolling chat
- ✅ Mobile-friendly design

### Available Commands (same as CLI):

#### Search Commands:
- `youtube search [query]` - Search YouTube videos
- `google search [query]` - Search Google
- `spotify play [song]` - Play Spotify song
- `spotify search [query]` - Search Spotify

#### Communication:
- `send email to [email] subject [subject] body [body]` - Send email
- `whatsapp send [phone] [message]` - Send WhatsApp message

#### Notes & Todos:
- `add note [title] [content]` - Add a note
- `show notes` - View all notes
- `search notes [query]` - Search notes
- `delete note [id]` - Delete a note

- `add todo [task]` - Add a todo
- `show todos` - View all todos
- `complete todo [id]` - Complete a todo
- `delete todo [id]` - Delete a todo

#### Language:
- Use the language dropdown to switch between English and Tamil
- The assistant will automatically detect and respond in the selected language

## Quick Commands

The web interface includes quick command buttons for common tasks:
- YouTube Search
- Google Search
- Add Note
- Add Todo
- Show Notes
- Show Todos

## Tips

1. **Links**: All URLs in responses are automatically clickable
2. **Auto-open**: Search results automatically open the first result in your browser
3. **Help**: Click the "Help" button to see all available commands
4. **Language**: Change language anytime using the dropdown menu

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5000)  # Change 5000 to another port
```

### Browser Not Opening
- Make sure the server is running
- Check the console for any error messages
- Try accessing `http://localhost:5000` instead

### Commands Not Working
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Make sure API keys are set in `.env` file (for Spotify, Email features)
- Check the browser console (F12) for JavaScript errors

