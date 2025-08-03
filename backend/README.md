# Flask Backend - 30-Day Voice Agent Challenge

A Flask backend with TTS (Text-to-Speech) REST API integration.

## Day 1 & 2 Features
- ✅ Flask web server
- ✅ HTML template serving
- ✅ REST API endpoints
- ✅ TTS API integration (Murf ready)
- ✅ JSON responses

## Setup

1. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the server:
```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

- `GET /` - Main HTML page
- `GET /hello` - Simple test endpoint
- `POST /api/tts` - Text-to-Speech conversion
- `GET /api/tts/demo` - Demo TTS endpoint

## Testing

Run the test script:
```bash
python test_tts.py
```

Or use curl:
```bash
# Test TTS endpoint
curl -X POST http://localhost:5000/api/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, world!"}'
```

## Project Structure
```
backend/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── test_tts.py        # API testing script
├── templates/         # HTML templates
│   └── index.html
└── static/           # Static files (CSS, JS)
    └── script.js
```
