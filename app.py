# Day 1: Simple Flask Voice Agent Setup
from flask import Flask, render_template

# Create Flask app
app = Flask(__name__)

@app.route('/')
def home():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/hello')
def hello():
    """Simple hello page"""
    return "<h1>Hello from Flask Backend!</h1><p>Your server is working!</p>"

if __name__ == '__main__':
    print("🚀 Day 1: Starting Simple Flask Server...")
    print("📍 Open your browser and go to: http://localhost:5000")
    
    app.run(debug=True, port=5000)
