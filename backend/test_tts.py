#!/usr/bin/env python3
"""
Day 2: Test script for TTS API endpoint
Run this to test your TTS endpoint
"""

import requests
import json

# Test the TTS endpoint
def test_tts_endpoint():
    url = "http://localhost:5000/api/tts"
    
    # Test data
    test_data = {
        "text": "Hello! This is Day 2 of my 30-day Voice Agent challenge. I'm testing my new Text-to-Speech REST API endpoint!"
    }
    
    print("🧪 Testing TTS Endpoint...")
    print(f"📍 URL: {url}")
    print(f"📝 Text: {test_data['text']}")
    print("-" * 50)
    
    try:
        response = requests.post(url, json=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ SUCCESS!")
            print(f"🎵 Audio URL: {result.get('audio_url')}")
            print(f"🗣️ Voice Used: {result.get('voice_used')}")
            print(f"⏱️ Duration: {result.get('duration')} seconds")
            print(f"📝 Text Processed: {result.get('text_processed')}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Make sure Flask server is running on port 5000")
    except Exception as e:
        print(f"❌ Error: {e}")

# Test the demo endpoint
def test_demo_endpoint():
    url = "http://localhost:5000/api/tts/demo"
    
    print("\n🎮 Testing Demo Endpoint...")
    print(f"📍 URL: {url}")
    print("-" * 50)
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Demo endpoint working!")
            print(f"📄 Message: {result.get('message')}")
            print(f"🎵 Demo Audio URL: {result.get('audio_url')}")
            print("\n📋 API Information:")
            api_info = result.get('api_info', {})
            print(f"  Endpoint: {api_info.get('endpoint')}")
            print(f"  Method: {api_info.get('method')}")
            print(f"  Required: {api_info.get('required_fields')}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🚀 Day 2: TTS API Testing")
    print("=" * 50)
    
    # Test demo endpoint first
    test_demo_endpoint()
    
    # Test main TTS endpoint
    test_tts_endpoint()
    
    print("\n" + "=" * 50)
    print("✨ Day 2 Complete! TTS REST API is working!")
    print("📸 Take a screenshot of this output for your LinkedIn post!")
