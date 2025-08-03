# Day 2: TTS API Testing Commands

## Test with curl (copy and paste these commands)

### Test Demo Endpoint (GET)
```bash
curl -X GET http://localhost:5000/api/tts/demo
```

### Test Main TTS Endpoint (POST)
```bash
curl -X POST http://localhost:5000/api/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello! This is my Day 2 TTS API test for the 30-day Voice Agent challenge!"}'
```

### Test with different text
```bash
curl -X POST http://localhost:5000/api/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Converting text to speech using Flask REST API and Murf integration!"}'
```

## Expected Response Format
```json
{
  "status": "success",
  "audio_url": "https://demo-audio-storage.com/tts-20250803201549.wav",
  "text_processed": "Your input text here",
  "voice_used": "en-US-sarah",
  "duration": 5.2,
  "timestamp": "2025-08-03T20:15:49.123456"
}
```

## API Documentation

### Endpoint: `/api/tts`
- **Method**: POST
- **Content-Type**: application/json
- **Required Fields**: 
  - `text` (string): The text to convert to speech

### Endpoint: `/api/tts/demo`
- **Method**: GET
- **Description**: Demo endpoint showing API capabilities

## For LinkedIn Post
📸 Take a screenshot of:
1. The terminal output showing successful API responses
2. The curl command and its JSON response
3. Your Flask app.py code showing the TTS endpoint

🎯 Perfect for demonstrating your Day 2 progress!
