// Day 1: Simple JavaScript for Voice Agent Project

// Simple function to show a hello message
function sayHello() {
    const messageDiv = document.getElementById('message');
    messageDiv.style.display = 'block';
    messageDiv.innerHTML = '<h3>👋 Hello from JavaScript!</h3><p>Your frontend is working perfectly!</p>';
}

// Function to test if server is running
function checkServer() {
    const messageDiv = document.getElementById('message');
    messageDiv.style.display = 'block';
    
    // Try to fetch from the /hello route
    fetch('/hello')
        .then(response => response.text())
        .then(data => {
            messageDiv.innerHTML = '<h3>✅ Server Test Successful!</h3><p>Flask backend is responding correctly.</p>';
        })
        .catch(error => {
            messageDiv.innerHTML = '<h3>❌ Server Test Failed</h3><p>Could not connect to Flask backend.</p>';
        });
}

// Show welcome message when page loads
window.onload = function() {
    console.log('Day 1: Voice Agent Project loaded successfully!');
    console.log('Flask backend + HTML frontend + JavaScript = Complete!');
};
