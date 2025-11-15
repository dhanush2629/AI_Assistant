"""
Flask web application for AI Assistant
"""
from flask import Flask, render_template, request, jsonify
from ai_assistant import AIAssistant
import sys
import os

app = Flask(__name__)
assistant = AIAssistant(language="en")

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/command', methods=['POST'])
def process_command():
    """Process user command via API"""
    try:
        data = request.get_json()
        command = data.get('command', '').strip()
        language = data.get('language', 'en')
        
        if not command:
            return jsonify({
                'success': False,
                'response': 'Please enter a command'
            })
        
        # Set language if changed
        if language != assistant.language_support.language:
            assistant.language_support.set_language(language)
        
        # Process command
        response = assistant.process_command(command)
        
        return jsonify({
            'success': True,
            'response': response,
            'language': assistant.language_support.language
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'response': f'Error: {str(e)}'
        })

@app.route('/api/help', methods=['GET'])
def get_help():
    """Get help text"""
    language = request.args.get('language', 'en')
    assistant.language_support.set_language(language)
    help_text = assistant.language_support.get_response('help')
    return jsonify({
        'help': help_text,
        'language': language
    })

@app.route('/api/language', methods=['POST'])
def set_language():
    """Set language"""
    try:
        data = request.get_json()
        language = data.get('language', 'en')
        result = assistant.language_support.set_language(language)
        return jsonify({
            'success': True,
            'message': result,
            'language': language
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

@app.route('/api/ai/status', methods=['GET'])
def ai_status():
    """Check if AI chat is available"""
    return jsonify({
        'available': assistant.ai_chat.is_available(),
        'message': 'AI chat is available' if assistant.ai_chat.is_available() else 'AI chat requires OpenAI API key'
    })

@app.route('/api/debug/env', methods=['GET'])
def debug_env():
    try:
        from openai import OpenAI
        openai_installed = True
    except Exception:
        openai_installed = False
    import config
    return jsonify({
        'openai_key_set': bool(config.OPENAI_API_KEY),
        'openai_installed': openai_installed,
        'ai_client_available': assistant.ai_chat.is_available()
    })

@app.route('/api/ai/clear', methods=['POST'])
def clear_chat():
    """Clear AI chat history"""
    try:
        assistant.ai_chat.clear_history()
        return jsonify({
            'success': True,
            'message': 'Chat history cleared'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

if __name__ == '__main__':
    # Set UTF-8 encoding for Windows
    if sys.platform == 'win32':
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    
    print("=" * 60)
    print("AI Assistant Web Interface")
    print("=" * 60)
    print("\nStarting web server...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(debug=True, host='127.0.0.1', port=5000)
