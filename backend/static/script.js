// Day 2: JavaScript for Voice Agent Project with TTS API

// Simple function to show a hello message
function sayHello() {
    const messageDiv = document.getElementById('message');
    messageDiv.style.display = 'block';
    messageDiv.innerHTML = '<h3>👋 Hello from Day 2!</h3><p>Your TTS-enabled voice agent frontend is working!</p>';
}

// Function to test if server is running
function checkServer() {
    const messageDiv = document.getElementById('message');
    messageDiv.style.display = 'block';
    
    // Try to fetch from the /hello route
    fetch('/hello')
        .then(response => response.text())
        .then(data => {
            messageDiv.innerHTML = '<h3>✅ Server Test Successful!</h3><p>Flask backend with TTS API is responding correctly.</p>';
        })
        .catch(error => {
            messageDiv.innerHTML = '<h3>❌ Server Test Failed</h3><p>Could not connect to Flask backend.</p>';
        });
}

// New function to test TTS API
function testTTSDemo() {
    const messageDiv = document.getElementById('message');
    messageDiv.style.display = 'block';
    messageDiv.innerHTML = '<h3>🎵 Testing TTS API...</h3><p>Connecting to Text-to-Speech endpoint...</p>';
    
    // Test the TTS demo endpoint
    fetch('/api/tts/demo')
        .then(response => response.json())
        .then(data => {
            if (data.status === 'success') {
                messageDiv.innerHTML = `
                    <h3>✅ TTS API Test Successful!</h3>
                    <p><strong>Audio URL:</strong> ${data.audio_url}</p>
                    <p><strong>Voice Used:</strong> ${data.voice_used}</p>
                    <p><strong>Text Processed:</strong> ${data.text_processed}</p>
                    <p><strong>Status:</strong> ${data.message}</p>
                `;
            } else {
                messageDiv.innerHTML = '<h3>❌ TTS API Test Failed</h3><p>API returned an error response.</p>';
            }
        })
        .catch(error => {
            messageDiv.innerHTML = '<h3>❌ TTS API Test Failed</h3><p>Could not connect to TTS endpoint.</p>';
        });
}

// Show welcome message when page loads
window.onload = function() {
    console.log('Day 2: Voice Agent with TTS API loaded successfully!');
    console.log('Flask backend + HTML frontend + JavaScript + TTS API = Complete!');
};
