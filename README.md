# 30-Day AI Voice Agent Challenge

A structured Flask backend with TTS API integration for building voice agents.

## Project Structure

```
30DaysofAgents/
├── backend/                 # Flask backend
│   ├── app.py              # Main Flask application  
│   ├── requirements.txt    # Python dependencies
│   ├── test_tts.py        # API testing script
│   ├── templates/         # HTML templates
│   │   └── index.html     # Main frontend page
│   ├── static/           # Static files
│   │   └── script.js     # JavaScript functionality
│   └── README.md         # Backend documentation
├── frontend/              # Frontend documentation
│   └── README.md         # Frontend info (files in backend/)
├── venv/                 # Python virtual environment
├── TTS_API_TESTING.md   # API testing guide
└── README.md            # This file
```

## Quick Start

### 1. Backend Setup (Flask)

```bash
cd backend
python3 -m venv ../venv
source ../venv/bin/activate  # On Windows: ..\venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Backend runs on: `http://localhost:5000`

### 2. Test TTS API

```bash
# From backend folder
python test_tts.py
```

Or use curl:
```bash
curl -X POST http://localhost:5000/api/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Day 2 of 30-day Voice Agent challenge!"}'
```

## Progress Tracker

### ✅ Day 1: Project Setup
- Flask backend with HTML serving
- Simple JavaScript interaction
- Project structure foundation

### ✅ Day 2: REST TTS API
- TTS endpoint accepting text
- Murf API integration (ready)
- JSON responses with audio URLs
- API testing with curl/Postman

### 🚧 Coming Next...
- Day 3: Frontend voice integration
- Day 4: Real-time audio playback
- Day 5: Voice recognition

## Features

- 🔥 **Flask Backend**: REST API with TTS endpoints
- 🎤 **Voice Ready**: Murf TTS API integration
- 📱 **Simple Frontend**: HTML + JavaScript interface  
- 🧪 **Testing**: Automated API testing scripts
- 📂 **Organized**: Clean folder structure
- 🚀 **Scalable**: Ready for daily enhancements

## API Endpoints

- `GET /` - Main HTML interface
- `GET /hello` - Health check
- `POST /api/tts` - Text-to-Speech conversion
- `GET /api/tts/demo` - Demo endpoint

Perfect foundation for 30 days of voice agent development! 🎯
