# Quick Start Guide

## Installation Steps

1. **Install Python 3.7 or higher** (if not already installed)

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional: Configure API keys** (for full functionality):
   - Create a `.env` file in the project root
   - Add your API credentials:
     ```
     SPOTIFY_CLIENT_ID=your_spotify_client_id
     SPOTIFY_CLIENT_SECRET=your_spotify_client_secret
     EMAIL_ADDRESS=your_email@gmail.com
     EMAIL_PASSWORD=your_app_password
     ```

4. **Run the assistant**:
   ```bash
   python main.py
   ```

## Getting API Credentials

### Spotify (Optional)
1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new app
3. Copy Client ID and Client Secret to `.env` file

### Gmail (Optional)
1. Enable 2-Factor Authentication on your Google account
2. Go to [Google App Passwords](https://myaccount.google.com/apppasswords)
3. Generate an app password for "Mail"
4. Use this password (not your regular password) in `.env`

## Basic Usage Examples

### Search YouTube
```
You: youtube search python tutorial
```

### Search Google
```
You: google search machine learning
```

### Add a Note
```
You: add note Meeting Notes Discussed project timeline and deadlines
```

### Add a Todo
```
You: add todo Complete documentation
```

### Switch Language
```
You: language ta
You: குறிப்பு சேர் தினசரி பணிகள்
```

### Get Help
```
You: help
```

## Notes

- **WhatsApp**: Requires WhatsApp Web to be open in your browser
- **Email**: Gmail requires App Password (not regular password)
- **Spotify**: Works without credentials for search, but needs credentials for full features
- **YouTube & Google**: Work without any API keys

## Troubleshooting

### Import Errors
If you get import errors, make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### WhatsApp Not Working
- Make sure WhatsApp Web is logged in on your default browser
- Check that pywhatkit is installed correctly

### Email Not Sending
- Verify you're using an App Password (not regular password) for Gmail
- Check that 2FA is enabled on your Google account
- Try using a different email provider's SMTP settings

### Spotify Not Working
- Verify your Client ID and Secret are correct
- Check that your Spotify app is active in the developer dashboard

