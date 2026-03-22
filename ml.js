const API_URL = 'http://localhost:8000';

const messageInput = document.getElementById('messageInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const resultsSection = document.getElementById('resultsSection');
const newAnalysisBtn = document.getElementById('newAnalysisBtn');

analyzeBtn.addEventListener('click', analyzeMessage);
newAnalysisBtn.addEventListener('click', resetAnalysis);

async function analyzeMessage() {
    const message = messageInput.value.trim();
    
    if (!message || message.length < 5) {
        alert('Please enter a message (at least 5 characters)');
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = '⚡ Analyzing...';

    try {
        const response = await fetch(`${API_URL}/analyze-ml`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: message })
        });

        const data = await response.json();

        if (data.error) {
            alert('Error: ' + data.message);
            return;
        }

        displayResults(data);
        
    } catch (error) {
        alert('Failed to connect to ML backend. Make sure server is running on port 5002.\n\nError: ' + error.message);
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = '⚡ Analyze with ML';
    }
}

function displayResults(data) {
    // Show results
    resultsSection.classList.remove('hidden');
    
    // Verdict badge
    const verdictBadge = document.getElementById('verdictBadge');
    verdictBadge.textContent = data.verdict;
    verdictBadge.className = 'verdict-badge verdict-' + data.verdict.toLowerCase();
    
    // Confidence
    const confidence = document.getElementById('confidence');
    const confidenceFill = document.getElementById('confidenceFill');
    const confidencePercent = Math.round(data.confidence * 100);
    
    confidence.textContent = data.confidence_level;
    confidenceFill.style.width = confidencePercent + '%';
    
    // Risk level
    document.getElementById('riskLevel').textContent = data.risk_level;
    
    // Spam score
    const spamScore = document.getElementById('spamScore');
    const spamFill = document.getElementById('spamFill');
    const spamPercent = Math.round(data.spam_score * 100);
    
    spamScore.textContent = spamPercent + '%';
    spamFill.style.width = spamPercent + '%';
    
    // Features
    const featuresGrid = document.getElementById('featuresGrid');
    const features = data.features;
    
    const featureItems = [
        { label: 'Words', value: features.word_count },
        { label: 'Characters', value: features.char_count },
        { label: 'URLs', value: features.has_url ? 'Yes' : 'No' },
        { label: 'Spam Keywords', value: features.spam_keyword_count },
        { label: 'Exclamations', value: features.exclamation_count },
        { label: 'CAPS', value: features.caps_count }
    ];
    
    featuresGrid.innerHTML = featureItems.map(item => `
        <div class="feature-item">
            <div class="feature-label">${item.label}</div>
            <div class="feature-value">${item.value}</div>
        </div>
    `).join('');
    
    // Indicators
    const indicatorsList = document.getElementById('indicatorsList');
    indicatorsList.innerHTML = data.indicators.map(ind => `<li>${ind}</li>`).join('');
    
    // Recommendations
    const recommendationsList = document.getElementById('recommendationsList');
    recommendationsList.innerHTML = data.recommendations.map(rec => `<li>${rec}</li>`).join('');
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

function resetAnalysis() {
    messageInput.value = '';
    resultsSection.classList.add('hidden');
    messageInput.focus();
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
