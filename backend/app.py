# Day 2: Flask Voice Agent with TTS REST API
from flask import Flask, render_template, request, jsonify
import requests
import json
import os
from datetime import datetime

# Create Flask app
app = Flask(__name__)

# Murf TTS API Configuration
MURF_API_URL = "https://api.murf.ai/v1/speech/generate"
MURF_API_KEY = "your-murf-api-key-here"  # Replace with your actual API key

@app.route('/')
def home():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/hello')
def hello():
    """Simple hello page"""
    return "<h1>Hello from Flask Backend!</h1><p>Your server is working!</p>"

@app.route('/api/tts', methods=['POST'])
def text_to_speech():
    """
    Day 2: REST TTS Endpoint
    Accepts text and converts it to speech using Murf API
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': 'Missing text parameter',
                'message': 'Please provide text in the request body'
            }), 400
        
        text_to_convert = data['text']
        
        # Prepare payload for Murf API
        murf_payload = {
            "voiceId": "en-US-sarah",  # Default voice
            "style": "Conversational",
            "text": text_to_convert,
            "rate": 0,
            "pitch": 0,
            "sampleRate": 48000,
            "format": "WAV",
            "channelType": "MONO",
            "pronunciationDictionary": {},
            "encodeAsBase64": False,
            "variation": 1,
            "audioDuration": 0,
            "modelVersion": "GEN2"
        }
        
        # Headers for Murf API
        headers = {
            'Content-Type': 'application/json',
            'api-key': MURF_API_KEY
        }
        
        # For demo purposes, we'll simulate the API call
        # In production, you would make the actual API call to Murf
        
        # Simulated response (replace with actual API call)
        simulated_response = {
            'status': 'success',
            'audio_url': f'https://demo-audio-storage.com/tts-{datetime.now().strftime("%Y%m%d%H%M%S")}.wav',
            'text_processed': text_to_convert,
            'voice_used': 'en-US-sarah',
            'duration': len(text_to_convert) * 0.1,  # Rough estimate
            'timestamp': datetime.now().isoformat()
        }
        
        # Uncomment below for actual Murf API call
        # response = requests.post(MURF_API_URL, json=murf_payload, headers=headers)
        # if response.status_code == 200:
        #     murf_response = response.json()
        #     return jsonify({
        #         'status': 'success',
        #         'audio_url': murf_response.get('audioFile'),
        #         'text_processed': text_to_convert,
        #         'murf_response': murf_response
        #     })
        # else:
        #     return jsonify({
        #         'error': 'TTS API Error',
        #         'message': f'Murf API returned status {response.status_code}'
        #     }), 500
        
        return jsonify(simulated_response)
        
    except Exception as e:
        return jsonify({
            'error': 'Server Error',
            'message': str(e)
        }), 500

@app.route('/api/tts/demo', methods=['GET'])
def tts_demo():
    """Demo endpoint for quick testing"""
    demo_text = "Hello! This is a demo of our Text-to-Speech API endpoint for Day 2 of the 30-day Voice Agent challenge."
    
    simulated_response = {
        'status': 'success',
        'message': 'Demo TTS endpoint working!',
        'audio_url': f'https://demo-audio-storage.com/demo-{datetime.now().strftime("%Y%m%d%H%M%S")}.wav',
        'text_processed': demo_text,
        'voice_used': 'en-US-sarah',
        'api_info': {
            'endpoint': '/api/tts',
            'method': 'POST',
            'required_fields': ['text'],
            'example_request': {
                'text': 'Hello, world! Convert this text to speech.'
            }
        }
    }
    
    return jsonify(simulated_response)

if __name__ == '__main__':
    print("🚀 Day 2: Starting Flask Server with TTS API...")
    print("📍 Main page: http://localhost:5000")
    print("🎤 TTS Endpoint: http://localhost:5000/api/tts (POST)")
    print("🧪 Demo Endpoint: http://localhost:5000/api/tts/demo (GET)")
    print("💡 Use curl or Postman to test the TTS endpoint!")
    
    app.run(debug=True, port=5000)
