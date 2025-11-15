"""
API integrations for various services
"""
import requests
import webbrowser
from typing import List, Dict, Optional
from googlesearch import search as google_search
from youtubesearchpython import VideosSearch
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
# Lazy import for pywhatkit to avoid connection check on import
try:
    import pywhatkit as pwt
    PWT_AVAILABLE = True
except Exception:
    PWT_AVAILABLE = False
    pwt = None
from datetime import datetime, timedelta
import config

class APIIntegrations:
    """Handles API integrations for various services"""
    
    def __init__(self):
        self.spotify_client = None
        self._init_spotify()
    
    def _init_spotify(self):
        """Initialize Spotify client if credentials are available"""
        if config.SPOTIFY_CLIENT_ID and config.SPOTIFY_CLIENT_SECRET:
            try:
                client_credentials_manager = SpotifyClientCredentials(
                    client_id=config.SPOTIFY_CLIENT_ID,
                    client_secret=config.SPOTIFY_CLIENT_SECRET
                )
                self.spotify_client = spotipy.Spotify(
                    client_credentials_manager=client_credentials_manager
                )
            except Exception as e:
                print(f"Spotify initialization error: {e}")
    
    # YouTube Search
    def search_youtube(self, query: str, limit: int = 5) -> List[Dict]:
        """Search YouTube for videos"""
        try:
            videos_search = VideosSearch(query, limit=limit)
            results = videos_search.result()
            videos = []
            for video in results.get("result", []):
                videos.append({
                    "title": video.get("title", ""),
                    "url": video.get("link", ""),
                    "duration": video.get("duration", ""),
                    "views": video.get("viewCount", {}).get("text", ""),
                    "channel": video.get("channel", {}).get("name", "")
                })
            return videos
        except Exception as e:
            return [{"error": f"YouTube search error: {str(e)}"}]
    
    def open_youtube_video(self, query: str):
        """Open YouTube video in browser"""
        videos = self.search_youtube(query, limit=1)
        if videos and "url" in videos[0]:
            webbrowser.open(videos[0]["url"])
            return f"Opening YouTube video: {videos[0].get('title', 'Video')}"
        return "No video found!"
    
    # Google Search
    def search_google(self, query: str, num_results: int = 5) -> List[Dict]:
        """Search Google and return results"""
        try:
            results = []
            search_iter = google_search(query, num_results=num_results, lang='en')
            for url in search_iter:
                results.append({"url": url})
                if len(results) >= num_results:
                    break
            if not results:
                # If no results, return the Google search URL as a result
                search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                results.append({"url": search_url, "is_search_page": True})
            return results
        except Exception as e:
            # On error, still return the Google search URL
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            return [{"url": search_url, "is_search_page": True, "error": str(e)}]
    
    def open_google_search(self, query: str):
        """Open Google search in browser"""
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        return f"Opened Google search for: {query}"
    
    # Spotify
    def search_spotify(self, query: str, limit: int = 5) -> List[Dict]:
        """Search Spotify for tracks"""
        if not self.spotify_client:
            return [{"error": "Spotify not configured. Please set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in .env"}]
        
        try:
            results = self.spotify_client.search(q=query, type='track', limit=limit)
            tracks = []
            for track in results.get('tracks', {}).get('items', []):
                tracks.append({
                    "name": track.get("name", ""),
                    "artist": ", ".join([a["name"] for a in track.get("artists", [])]),
                    "album": track.get("album", {}).get("name", ""),
                    "url": track.get("external_urls", {}).get("spotify", ""),
                    "preview_url": track.get("preview_url", "")
                })
            return tracks
        except Exception as e:
            return [{"error": f"Spotify search error: {str(e)}"}]
    
    def play_spotify(self, query: str):
        """Open Spotify track in browser"""
        tracks = self.search_spotify(query, limit=1)
        if tracks and "url" in tracks[0] and "error" not in tracks[0]:
            webbrowser.open(tracks[0]["url"])
            return f"Opening Spotify: {tracks[0].get('name', 'Track')} by {tracks[0].get('artist', 'Artist')}"
        return tracks[0].get("error", "No track found!") if tracks else "No track found!"
    
    # Email
    def send_email(self, to_email: str, subject: str, body: str) -> str:
        """Send an email"""
        if not config.EMAIL_ADDRESS or not config.EMAIL_PASSWORD:
            return "Email not configured. Please set EMAIL_ADDRESS and EMAIL_PASSWORD in .env"
        
        try:
            msg = MIMEMultipart()
            msg['From'] = config.EMAIL_ADDRESS
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))
            
            # Gmail SMTP server
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
            text = msg.as_string()
            server.sendmail(config.EMAIL_ADDRESS, to_email, text)
            server.quit()
            
            return f"Email sent successfully to {to_email}!"
        except Exception as e:
            return f"Error sending email: {str(e)}"
    
    # WhatsApp (using pywhatkit - requires WhatsApp Web)
    def send_whatsapp_message(self, phone_number: str, message: str, hour: int = None, minute: int = None) -> str:
        """Send WhatsApp message (opens WhatsApp Web)"""
        if not PWT_AVAILABLE:
            return "WhatsApp feature not available. Please check internet connection and ensure pywhatkit is installed."
        try:
            if hour is None or minute is None:
                # Send immediately (next minute)
                now = datetime.now() + timedelta(minutes=1)
                hour = now.hour
                minute = now.minute
            
            # Format phone number (remove any non-digits)
            phone = ''.join(filter(str.isdigit, phone_number))
            
            pwt.sendwhatmsg(f"+{phone}", message, hour, minute)
            return f"WhatsApp message scheduled to {phone_number} at {hour}:{minute:02d}"
        except Exception as e:
            return f"Error sending WhatsApp message: {str(e)}"
    
    def send_whatsapp_instant(self, phone_number: str, message: str) -> str:
        """Send WhatsApp message instantly"""
        if not PWT_AVAILABLE:
            return "WhatsApp feature not available. Please check internet connection and ensure pywhatkit is installed."
        try:
            phone = ''.join(filter(str.isdigit, phone_number))
            pwt.sendwhatmsg_instantly(f"+{phone}", message, wait_time=15, tab_close=True)
            return f"WhatsApp message sent to {phone_number}!"
        except Exception as e:
            return f"Error sending WhatsApp message: {str(e)}"

