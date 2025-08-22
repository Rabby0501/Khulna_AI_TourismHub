document.addEventListener('DOMContentLoaded', function() {
    const chatContainer = document.getElementById('chat-container');
    const questionInput = document.getElementById('question-input');
    const askButton = document.getElementById('ask-btn');
    
    function addMessage(sender, text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `chat-message ${sender}`;
        messageDiv.innerHTML = `<strong>${sender === 'user' ? 'You' : 'Guide'}:</strong> ${text}`;
        chatContainer.appendChild(messageDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }
    
    askButton.addEventListener('click', async function() {
        const question = questionInput.value.trim();
        if (!question) return;
        
        // Add user message
        addMessage('user', question);
        questionInput.value = '';
        
        try {
            const response = await fetch('/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question })
            });
            
            const data = await response.json();
            addMessage('bot', data.answer);
        } catch (error) {
            addMessage('bot', 'Sorry, I encountered an error. Please try again.');
        }
    });
    
    // Allow pressing Enter to submit
    questionInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            askButton.click();
        }
    });
});