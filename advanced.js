const API_URL = 'http://localhost:8000';

let currentSessionId = null;
let conversationData = [];
let extractedInfo = [];

// Elements
const messageInput = document.getElementById('messageInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const analysisResults = document.getElementById('analysisResults');
const generateTrapBtn = document.getElementById('generateTrapBtn');
const startChatBtn = document.getElementById('startChatBtn');
const userContext = document.getElementById('userContext');
const addResponseBtn = document.getElementById('addResponseBtn');
const deepAnalysisBtn = document.getElementById('deepAnalysisBtn');
const newAnalysisBtn = document.getElementById('newAnalysisBtn');

// Chat elements
const scammerInput = document.getElementById('scammerInput');
const sendChatBtn = document.getElementById('sendChatBtn');
const chatMessages = document.getElementById('chatMessages');
const extractedInfoList = document.getElementById('extractedInfoList');
const viewSummaryBtn = document.getElementById('viewSummaryBtn');
const endChatBtn = document.getElementById('endChatBtn');

// Step sections
const step1 = document.getElementById('step1');
const step2 = document.getElementById('step2');
const stepChat = document.getElementById('stepChat');
const step3 = document.getElementById('step3');

// Event listeners
analyzeBtn.addEventListener('click', performInitialAnalysis);
if (generateTrapBtn) generateTrapBtn.addEventListener('click', generateTrapQuestions);
if (startChatBtn) startChatBtn.addEventListener('click', startLiveChat);
if (sendChatBtn) sendChatBtn.addEventListener('click', sendToScammer);
if (viewSummaryBtn) viewSummaryBtn.addEventListener('click', viewChatSummary);
if (endChatBtn) endChatBtn.addEventListener('click', endChatAndAnalyze);
if (addResponseBtn) addResponseBtn.addEventListener('click', addConversationInput);
if (deepAnalysisBtn) deepAnalysisBtn.addEventListener('click', performDeepAnalysis);
newAnalysisBtn.addEventListener('click', resetAnalysis);

async function performInitialAnalysis() {
    const message = messageInput.value.trim();
    
    if (!message || message.length < 10) {
        alert('Please enter a message (at least 10 characters)');
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = '🧠 AI is thinking deeply...';

    try {
        const response = await fetch(`${API_URL}/analyze-advanced`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: message })
        });

        const data = await response.json();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        currentSessionId = data.session_id;
        displayAnalysisResults(data);
        
    } catch (error) {
        alert('Failed to connect to backend. Make sure server is running on port 5001.\n\nError: ' + error.message);
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = '🔍 Analyze with AI Reasoning';
    }
}

function displayAnalysisResults(data) {
    // Show results
    analysisResults.classList.remove('hidden');
    
    // Verdict badge
    const verdictBadge = document.getElementById('verdictBadge');
    verdictBadge.textContent = data.verdict;
    verdictBadge.className = 'verdict-badge verdict-' + data.verdict.toLowerCase();
    
    // Metrics
    document.getElementById('confidence').textContent = data.confidence;
    document.getElementById('riskLevel').textContent = data.risk_level;
    
    // Scam type
    const scamTypeSection = document.getElementById('scamTypeSection');
    if (data.scam_type) {
        scamTypeSection.style.display = 'block';
        document.getElementById('scamType').textContent = data.scam_type;
    } else {
        scamTypeSection.style.display = 'none';
    }
    
    // Reasoning chain
    const reasoningChain = document.getElementById('reasoningChain');
    reasoningChain.innerHTML = data.reasoning_chain.map(r => `<li>${r}</li>`).join('');
    
    // Suspicious indicators
    const suspiciousIndicators = document.getElementById('suspiciousIndicators');
    suspiciousIndicators.innerHTML = data.suspicious_indicators.map(s => `<li>${s}</li>`).join('');
    
    // Scammer's goal
    const scammerGoalSection = document.getElementById('scammerGoalSection');
    if (data.scammer_goal) {
        scammerGoalSection.style.display = 'block';
        document.getElementById('scammerGoal').textContent = data.scammer_goal;
    } else {
        scammerGoalSection.style.display = 'none';
    }
    
    // Trap strategy
    const trapStrategySection = document.getElementById('trapStrategySection');
    if (data.trap_strategy) {
        trapStrategySection.style.display = 'block';
        document.getElementById('trapStrategy').textContent = data.trap_strategy;
    } else {
        trapStrategySection.style.display = 'none';
    }
    
    // Scroll to results
    analysisResults.scrollIntoView({ behavior: 'smooth' });
}

async function generateTrapQuestions() {
    if (!currentSessionId) {
        alert('No active session');
        return;
    }

    generateTrapBtn.disabled = true;
    generateTrapBtn.textContent = '🧠 Generating trap questions...';

    try {
        const response = await fetch(`${API_URL}/generate-trap`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                session_id: currentSessionId,
                user_context: userContext.value.trim()
            })
        });

        const data = await response.json();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        displayTrapQuestions(data);
        
        // Move to step 2
        step1.classList.remove('active');
        step2.classList.add('active');
        window.scrollTo({ top: 0, behavior: 'smooth' });
        
    } catch (error) {
        alert('Error: ' + error.message);
    } finally {
        generateTrapBtn.disabled = false;
        generateTrapBtn.textContent = '➡️ Generate Trap Questions';
    }
}

function displayTrapQuestions(data) {
    // Display questions
    const questionsContainer = document.getElementById('trapQuestions');
    questionsContainer.innerHTML = data.questions.map((q, i) => `
        <div class="question-card">
            <h5>Question ${i + 1}</h5>
            <div class="question-text">${q.question}</div>
            <div class="purpose"><strong>Purpose:</strong> ${q.purpose}</div>
        </div>
    `).join('');
    
    // Display red flags
    const redFlags = document.getElementById('redFlags');
    redFlags.innerHTML = data.red_flags.map(f => `<li>${f}</li>`).join('');
    
    // Display safe tips
    const safeTips = document.getElementById('safeTips');
    safeTips.innerHTML = data.safe_engagement_tips.map(t => `<li>${t}</li>`).join('');
    
    // Initialize conversation inputs
    conversationData = [];
    const conversationInputs = document.getElementById('conversationInputs');
    conversationInputs.innerHTML = '';
    
    // Add first input
    addConversationInput();
}

function addConversationInput() {
    const conversationInputs = document.getElementById('conversationInputs');
    const index = conversationData.length;
    
    const inputDiv = document.createElement('div');
    inputDiv.className = 'conversation-input';
    inputDiv.innerHTML = `
        <label>Question ${index + 1}:</label>
        <textarea class="conv-question" placeholder="Enter the question you asked..."></textarea>
        <label>Scammer's Response:</label>
        <textarea class="conv-answer" placeholder="Enter the scammer's response..."></textarea>
    `;
    
    conversationInputs.appendChild(inputDiv);
    conversationData.push({ question: '', answer: '' });
}

async function performDeepAnalysis() {
    if (!currentSessionId) {
        alert('No active session');
        return;
    }

    // Collect conversation data
    const questions = document.querySelectorAll('.conv-question');
    const answers = document.querySelectorAll('.conv-answer');
    
    const conversation = [];
    for (let i = 0; i < questions.length; i++) {
        const q = questions[i].value.trim();
        const a = answers[i].value.trim();
        if (q && a) {
            conversation.push({ question: q, answer: a });
        }
    }

    if (conversation.length === 0) {
        alert('Please add at least one question-answer pair');
        return;
    }

    // Move to step 3
    step2.classList.remove('active');
    step3.classList.add('active');
    window.scrollTo({ top: 0, behavior: 'smooth' });

    // Show loading
    document.getElementById('loadingSpinner').style.display = 'block';
    document.getElementById('deepAnalysisContent').classList.add('hidden');

    try {
        const response = await fetch(`${API_URL}/deep-analysis`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                session_id: currentSessionId,
                conversation: conversation
            })
        });

        const data = await response.json();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        displayDeepAnalysis(data);
        
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

function displayDeepAnalysis(data) {
    document.getElementById('loadingSpinner').style.display = 'none';
    
    const content = document.getElementById('deepAnalysisContent');
    content.classList.remove('hidden');
    content.textContent = data.deep_analysis;
}

function resetAnalysis() {
    // Reset all
    currentSessionId = null;
    conversationData = [];
    messageInput.value = '';
    userContext.value = '';
    
    // Hide results
    analysisResults.classList.add('hidden');
    
    // Reset steps
    step3.classList.remove('active');
    step2.classList.remove('active');
    step1.classList.add('active');
    
    window.scrollTo({ top: 0, behavior: 'smooth' });
}


// Live Chat Functions
function startLiveChat() {
    console.log('startLiveChat called');
    console.log('currentSessionId:', currentSessionId);
    
    if (!currentSessionId) {
        alert('No active session. Please analyze a message first.');
        return;
    }

    console.log('Moving to chat step...');
    
    // Move to chat step
    step1.classList.remove('active');
    stepChat.classList.add('active');
    window.scrollTo({ top: 0, behavior: 'smooth' });
    
    // Reset chat
    chatMessages.innerHTML = '<div class="system-message">🤖 AI Chatbot initialized. The AI will respond like a potential victim to extract information from the scammer.</div>';
    extractedInfo = [];
    updateExtractedInfo();
    
    console.log('Chat started successfully');
}

async function sendToScammer() {
    const scammerMessage = scammerInput.value.trim();
    
    if (!scammerMessage) {
        alert('Please enter scammer\'s message');
        return;
    }

    // Display scammer message
    addMessageToChat('scammer', scammerMessage);
    scammerInput.value = '';
    
    // Show typing indicator
    const typingDiv = document.createElement('div');
    typingDiv.className = 'chat-message message-bot';
    typingDiv.id = 'typing-indicator';
    typingDiv.innerHTML = `
        <div class="message-label">AI Bot (thinking...)</div>
        <div class="typing-indicator">
            <span></span><span></span><span></span>
        </div>
    `;
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    sendChatBtn.disabled = true;
    sendChatBtn.textContent = '🤖 AI is thinking...';

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: currentSessionId,
                scammer_message: scammerMessage
            })
        });

        const data = await response.json();

        // Remove typing indicator
        document.getElementById('typing-indicator')?.remove();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        // Display bot response
        addMessageToChat('bot', data.bot_response);
        
        // Update extracted info
        if (data.extracted_info && data.extracted_info.length > 0) {
            extractedInfo.push(...data.extracted_info);
            updateExtractedInfo();
        }

    } catch (error) {
        document.getElementById('typing-indicator')?.remove();
        alert('Error: ' + error.message);
    } finally {
        sendChatBtn.disabled = false;
        sendChatBtn.textContent = 'Send to AI';
    }
}

function addMessageToChat(role, message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message message-${role}`;
    
    const label = role === 'scammer' ? '🔴 Scammer' : '🤖 AI Bot';
    
    messageDiv.innerHTML = `
        <div class="message-label">${label}</div>
        <div class="message-bubble">${escapeHtml(message)}</div>
    `;
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function updateExtractedInfo() {
    if (extractedInfo.length === 0) {
        extractedInfoList.innerHTML = '<li style="color: #9ca3af;">No information extracted yet...</li>';
    } else {
        extractedInfoList.innerHTML = extractedInfo.map(info => `<li>✓ ${escapeHtml(info)}</li>`).join('');
    }
}

async function viewChatSummary() {
    if (!currentSessionId) {
        alert('No active session');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/chat-summary/${currentSessionId}`);
        const data = await response.json();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        // Create modal
        const modal = document.createElement('div');
        modal.className = 'chat-summary-modal';
        modal.innerHTML = `
            <div class="summary-content">
                <button class="close-modal" onclick="this.parentElement.parentElement.remove()">×</button>
                <h3>📊 Conversation Summary</h3>
                <p><strong>Total Messages:</strong> ${data.summary.total_messages}</p>
                <h4>Extracted Information:</h4>
                <ul>
                    ${data.summary.extracted_info.map(info => `<li>${escapeHtml(info)}</li>`).join('')}
                </ul>
                <h4>Full Conversation:</h4>
                <div style="max-height: 300px; overflow-y: auto; background: #f9fafb; padding: 15px; border-radius: 8px;">
                    ${data.summary.conversation.map(msg => `
                        <div style="margin-bottom: 10px;">
                            <strong>${msg.role === 'scammer' ? '🔴 Scammer' : '🤖 AI Bot'}:</strong>
                            <p style="margin: 5px 0; padding: 10px; background: white; border-radius: 6px;">${escapeHtml(msg.message)}</p>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
        document.body.appendChild(modal);

    } catch (error) {
        alert('Error: ' + error.message);
    }
}

function endChatAndAnalyze() {
    if (confirm('End chat and move to deep analysis?')) {
        // Move to step 3
        stepChat.classList.remove('active');
        step3.classList.add('active');
        window.scrollTo({ top: 0, behavior: 'smooth' });
        
        // Show summary in step 3
        viewChatSummary();
    }
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
