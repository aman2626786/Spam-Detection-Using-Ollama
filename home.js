// Navigation functionality
const navButtons = document.querySelectorAll('.nav-btn');
const pages = document.querySelectorAll('.page-content');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    console.log('Home page loaded');
    showPage('home');
});

// Navigation button click handlers
navButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const page = btn.getAttribute('data-page');
        switchPage(page);
    });
});

function switchPage(pageName) {
    console.log('Switching to page:', pageName);
    
    // Update navigation buttons
    navButtons.forEach(btn => {
        if (btn.getAttribute('data-page') === pageName) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
    
    // Update page content
    pages.forEach(page => {
        if (page.id === `${pageName}-page`) {
            page.classList.add('active');
        } else {
            page.classList.remove('active');
        }
    });
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function showPage(pageName) {
    switchPage(pageName);
}

// Card click handlers
document.querySelectorAll('.feature-card').forEach(card => {
    card.addEventListener('click', function(e) {
        // Don't trigger if clicking the button
        if (e.target.classList.contains('card-btn')) {
            return;
        }
        
        // Get the page from onclick attribute
        const onclick = this.getAttribute('onclick');
        if (onclick) {
            const match = onclick.match(/switchPage\('(.+?)'\)/);
            if (match) {
                switchPage(match[1]);
            }
        }
    });
});

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Alt + 1 = Home
    if (e.altKey && e.key === '1') {
        switchPage('home');
    }
    // Alt + 2 = ML
    if (e.altKey && e.key === '2') {
        switchPage('ml');
    }
    // Alt + 3 = Advanced
    if (e.altKey && e.key === '3') {
        switchPage('advanced');
    }
});

console.log('Home.js loaded successfully');
console.log('Keyboard shortcuts: Alt+1 (Home), Alt+2 (ML), Alt+3 (Advanced)');
