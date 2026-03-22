const analyzeBtn = document.getElementById('analyzeBtn');
const messageInput = document.getElementById('messageInput');
const resultsSection = document.getElementById('resultsSection');
const newAnalysisBtn = document.getElementById('newAnalysisBtn');

const API_URL = 'http://localhost:8000';

analyzeBtn.addEventListener('click', analyzeMessage);
newAnalysisBtn.addEventListener('click', resetAnalysis);

async function analyzeMessage() {
    const message = messageInput.value.trim();
    
    if (!message) {
        alert('Please enter a message to analyze');
        return;
    }

    // Show loading state
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = 'Analyzing...';

    try {
        // Call backend API
        const response = await fetch(`${API_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text: message })
        });

        const data = await response.json();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        displayResults(data);
        
    } catch (error) {
        alert('Failed to connect to backend. Make sure the Flask server is running on port 5000.\n\nError: ' + error.message);
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = 'Analyze Message';
    }
}

// This function is no longer needed - backend handles analysis

function displayResults(data) {
    // Show results section
    resultsSection.classList.remove('hidden');
    resultsSection.scrollIntoView({ behavior: 'smooth' });
    
    const verdict = data.final_prediction;
    const confidence = data.confidence;
    const trustScore = data.trust_score;
    
    // Set badge
    const badge = document.getElementById('resultBadge');
    badge.textContent = `${verdict} (Trust: ${trustScore}/100)`;
    badge.className = 'result-badge badge-' + verdict.toLowerCase();
    
    // Set confidence
    const confidenceFill = document.getElementById('confidenceFill');
    const confidenceText = document.getElementById('confidenceText');
    const confidencePercent = confidence === 'High' ? 90 : confidence === 'Medium' ? 60 : 30;
    
    confidenceFill.style.width = confidencePercent + '%';
    confidenceFill.className = 'confidence-fill ' + confidence.toLowerCase();
    confidenceText.textContent = confidence;
    
    // Set reasons
    const reasonList = document.getElementById('reasonList');
    const reasons = data.llm_result.reason || [];
    reasonList.innerHTML = reasons.map(r => `<li>${r}</li>`).join('');
    
    // Set suspicious indicators
    const suspiciousSection = document.getElementById('suspiciousSection');
    const suspiciousList = document.getElementById('suspiciousList');
    const indicators = data.llm_result.suspicious_indicators || [];
    
    if (indicators.length > 0) {
        suspiciousSection.style.display = 'block';
        suspiciousList.innerHTML = indicators.map(s => `<li>${s}</li>`).join('');
    } else {
        suspiciousSection.style.display = 'none';
    }
    
    // Set scam type
    const scamTypeSection = document.getElementById('scamTypeSection');
    const scamType = document.getElementById('scamType');
    
    if (data.llm_result.scam_type && data.llm_result.scam_type !== 'None') {
        scamTypeSection.style.display = 'block';
        scamType.textContent = data.llm_result.scam_type;
    } else {
        scamTypeSection.style.display = 'none';
    }
    
    // Set advice
    const adviceList = document.getElementById('adviceList');
    adviceList.innerHTML = data.advice.map(a => `<li>${a}</li>`).join('');
    
    // Generate follow-up questions
    generateFollowUpQuestions(data);
}

function generateFollowUpQuestions(data) {
    const questionsList = document.getElementById('questionsList');
    const questions = data.follow_up_questions || [];
    
    if (questions.length > 0) {
        questionsList.innerHTML = questions.map((q, i) => 
            `<div class="question-item">${i + 1}. ${q}</div>`
        ).join('');
    } else {
        // Fallback questions
        const verdict = data.final_prediction;
        let fallbackQuestions = [];
        
        if (verdict === 'Scam' || verdict === 'Fake') {
            fallbackQuestions = [
                'Did you receive this message from an unknown or unexpected sender?',
                'Does the message contain any links? If yes, did you click on them?',
                'Were you asked to provide personal information, passwords, or payment details?'
            ];
        } else {
            fallbackQuestions = [
                'Do you personally know the sender of this message?',
                'Does this message align with communications you were expecting?',
                'Have you verified the sender through official channels?'
            ];
        }
        
        questionsList.innerHTML = fallbackQuestions.map((q, i) => 
            `<div class="question-item">${i + 1}. ${q}</div>`
        ).join('');
    }
}

function resetAnalysis() {
    messageInput.value = '';
    resultsSection.classList.add('hidden');
    messageInput.focus();
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
