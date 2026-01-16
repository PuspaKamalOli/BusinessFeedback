// Force CSS Styling - Ensure Modern UI is Applied
document.addEventListener('DOMContentLoaded', function() {
    // Force apply modern classes and styles
    forceApplyStyling();
    
    // Add interactive features
    addInteractiveFeatures();
    
    // Animate statistics
    animateStatistics();
});

function forceApplyStyling() {
    // Force apply modern classes to existing elements
    const heroSection = document.querySelector('.modern-hero-section');
    if (heroSection) {
        heroSection.style.cssText = `
            background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%) !important;
            min-height: 100vh !important;
            display: flex !important;
            align-items: center !important;
            position: relative !important;
            overflow: hidden !important;
            color: white !important;
            padding: 2rem 0 !important;
        `;
    }
    
    // Force apply styles to hero title
    const heroTitle = document.querySelector('.modern-hero-title');
    if (heroTitle) {
        heroTitle.style.cssText = `
            font-size: 3.5rem !important;
            font-weight: 800 !important;
            color: white !important;
            margin-bottom: 1.5rem !important;
            line-height: 1.1 !important;
        `;
    }
    
    // Force apply styles to hero subtitle
    const heroSubtitle = document.querySelector('.modern-hero-subtitle');
    if (heroSubtitle) {
        heroSubtitle.style.cssText = `
            font-size: 1.25rem !important;
            color: rgba(255, 255, 255, 0.9) !important;
            margin-bottom: 2rem !important;
            line-height: 1.6 !important;
        `;
    }
    
    // Force apply styles to buttons (only primary buttons, not outline buttons)
    const buttons = document.querySelectorAll('.modern-button, .btn');
    buttons.forEach(button => {
        if ((button.classList.contains('modern-button-primary') || button.classList.contains('btn-primary')) && 
            !button.classList.contains('btn-outline-primary') && 
            !button.classList.contains('btn-outline-secondary') &&
            !button.classList.contains('btn-outline-success') &&
            !button.classList.contains('btn-outline-danger') &&
            !button.classList.contains('btn-outline-warning') &&
            !button.classList.contains('btn-outline-info') &&
            !button.classList.contains('btn-white')) {
            button.style.cssText = `
                background: linear-gradient(135deg, #fbbf24, #f59e0b) !important;
                color: white !important;
                border: none !important;
                padding: 0.875rem 1.75rem !important;
                border-radius: 0.75rem !important;
                font-weight: 600 !important;
                text-decoration: none !important;
                display: inline-flex !important;
                align-items: center !important;
                justify-content: center !important;
                gap: 0.5rem !important;
                transition: all 0.3s ease !important;
                box-shadow: 0 4px 15px rgba(251, 191, 36, 0.3) !important;
            `;
        }
    });
    
    // Force apply styles to stat cards
    const statCards = document.querySelectorAll('.modern-stat-card');
    statCards.forEach(card => {
        card.style.cssText = `
            background: rgba(255, 255, 255, 0.1) !important;
            backdrop-filter: blur(10px) !important;
            border: 1px solid rgba(255, 255, 255, 0.2) !important;
            text-align: center !important;
            padding: 1.5rem !important;
            border-radius: 1rem !important;
            transition: all 0.3s ease !important;
        `;
    });
    
    // Force apply styles to feature cards
    const featureCards = document.querySelectorAll('.modern-feature-card');
    featureCards.forEach(card => {
        card.style.cssText = `
            text-align: center !important;
            padding: 2rem !important;
            background: white !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 1rem !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1) !important;
        `;
    });
    
    // Force apply styles to business cards
    const businessCards = document.querySelectorAll('.business-card');
    businessCards.forEach(card => {
        card.style.cssText = `
            background: white !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 1rem !important;
            padding: 1.5rem !important;
            height: 100% !important;
            transition: all 0.3s ease !important;
            position: relative !important;
            overflow: hidden !important;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1) !important;
        `;
    });
    
    // Force apply styles to feedback cards
    const feedbackCards = document.querySelectorAll('.feedback-card');
    feedbackCards.forEach(card => {
        card.style.cssText = `
            background: white !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 1rem !important;
            padding: 1.5rem !important;
            height: 100% !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1) !important;
            border-left: 4px solid #2563eb !important;
        `;
    });
    
    // Force apply body styles
    document.body.style.cssText = `
        background-color: #ffffff !important;
        color: #0f172a !important;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        line-height: 1.6 !important;
    `;
}

function addInteractiveFeatures() {
    // Add hover effects to cards
    const cards = document.querySelectorAll('.business-card, .feedback-card, .modern-feature-card, .card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
            this.style.boxShadow = '0 8px 25px rgba(0, 0, 0, 0.1)';
            this.style.borderColor = '#2563eb';
            this.style.transition = 'all 0.3s ease';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '0 1px 3px rgba(0, 0, 0, 0.1)';
            this.style.borderColor = '#e2e8f0';
        });
        
        // Add click animation
        card.addEventListener('mousedown', function() {
            this.style.transform = 'translateY(-1px)';
        });
        
        card.addEventListener('mouseup', function() {
            this.style.transform = 'translateY(-2px)';
        });
    });
    
    // Add hover effects to buttons (only primary buttons, not outline buttons)
    const buttons = document.querySelectorAll('.modern-button, .btn');
    buttons.forEach(button => {
        button.addEventListener('mouseenter', function() {
            if ((this.classList.contains('modern-button-primary') || this.classList.contains('btn-primary')) && 
                !this.classList.contains('btn-outline-primary') && 
                !this.classList.contains('btn-outline-secondary') &&
                !this.classList.contains('btn-outline-success') &&
                !this.classList.contains('btn-outline-danger') &&
                !this.classList.contains('btn-outline-warning') &&
                !this.classList.contains('btn-outline-info') &&
                !this.classList.contains('btn-white')) {
                this.style.background = 'linear-gradient(135deg, #f59e0b, #d97706)';
                this.style.transform = 'translateY(-1px)';
                this.style.boxShadow = '0 12px 30px rgba(251, 191, 36, 0.4)';
            }
        });
        
        button.addEventListener('mouseleave', function() {
            if ((this.classList.contains('modern-button-primary') || this.classList.contains('btn-primary')) && 
                !this.classList.contains('btn-outline-primary') && 
                !this.classList.contains('btn-outline-secondary') &&
                !this.classList.contains('btn-outline-success') &&
                !this.classList.contains('btn-outline-danger') &&
                !this.classList.contains('btn-outline-warning') &&
                !this.classList.contains('btn-outline-info') &&
                !this.classList.contains('btn-white')) {
                this.style.background = 'linear-gradient(135deg, #fbbf24, #f59e0b)';
                this.style.transform = 'translateY(0)';
                this.style.boxShadow = '0 4px 15px rgba(251, 191, 36, 0.3)';
            }
        });
        
        // Add ripple effect
        button.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.cssText = `
                position: absolute;
                width: ${size}px;
                height: ${size}px;
                left: ${x}px;
                top: ${y}px;
                background: rgba(255, 255, 255, 0.3);
                border-radius: 50%;
                transform: scale(0);
                animation: ripple 0.6s linear;
                pointer-events: none;
            `;
            
            this.style.position = 'relative';
            this.style.overflow = 'hidden';
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
    
    // Add floating animation to hero elements
    const heroElements = document.querySelectorAll('.modern-hero-title, .modern-hero-subtitle');
    heroElements.forEach(element => {
        element.style.animation = 'float 3s ease-in-out infinite';
    });
    
    // Add pulse animation to important elements
    const pulseElements = document.querySelectorAll('.modern-stat-value, .rating');
    pulseElements.forEach(element => {
        element.style.animation = 'pulse 2s infinite';
    });
    
    // Add glow effect to primary elements
    const glowElements = document.querySelectorAll('.btn-primary, .modern-button-primary');
    glowElements.forEach(element => {
        element.style.animation = 'glow 2s ease-in-out infinite alternate';
    });
}

function animateStatistics() {
    const statValues = document.querySelectorAll('.modern-stat-value');
    
    statValues.forEach(stat => {
        const target = parseInt(stat.textContent) || 0;
        animateCounter(stat, 0, target, 2000);
    });
}

function animateCounter(element, start, end, duration) {
    const startTime = performance.now();
    
    function updateCounter(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        
        // Easing function for smooth animation
        const easeOutQuart = 1 - Math.pow(1 - progress, 4);
        const current = Math.floor(start + (end - start) * easeOutQuart);
        
        element.textContent = current;
        
        if (progress < 1) {
            requestAnimationFrame(updateCounter);
        }
    }
    
    requestAnimationFrame(updateCounter);
}

// Add CSS animations
const forceStyle = document.createElement('style');
forceStyle.textContent = `
    @keyframes ripple {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
    
    @keyframes float {
        0%, 100% {
            transform: translateY(0px);
        }
        50% {
            transform: translateY(-3px);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            transform: scale(1);
        }
        50% {
            transform: scale(1.05);
        }
    }
    
    @keyframes glow {
        from {
            box-shadow: 0 0 5px rgba(251, 191, 36, 0.5);
        }
        to {
            box-shadow: 0 0 20px rgba(251, 191, 36, 0.8), 0 0 30px rgba(251, 191, 36, 0.6);
        }
    }
`;
document.head.appendChild(forceStyle);
