// Modern UI JavaScript for BusinessFeedback
document.addEventListener('DOMContentLoaded', function() {
    // Initialize modern UI components
    initializeModernUI();
    
    // Load statistics with animation
    loadStatistics();
    
    // Setup intersection observer for animations
    setupIntersectionObserver();
    
    // Setup modern form interactions
    setupModernForms();
});

function initializeModernUI() {
    // Add modern classes to existing elements
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.classList.add('modern-card');
    });
    
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(button => {
        if (!button.classList.contains('modern-button')) {
            button.classList.add('modern-button');
        }
    });
    
    // Add hover effects to business cards
    const businessCards = document.querySelectorAll('.business-card');
    businessCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
            this.style.boxShadow = 'var(--shadow-lg)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = 'var(--shadow-sm)';
        });
    });
}

function loadStatistics() {
    // Animate statistics counters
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

function setupIntersectionObserver() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                // Add different animations based on element type
                if (entry.target.classList.contains('modern-feature-card')) {
                    entry.target.classList.add('modern-animate-fade-in-up');
                } else if (entry.target.classList.contains('business-card')) {
                    entry.target.classList.add('modern-animate-scale-in');
                } else if (entry.target.classList.contains('feedback-card')) {
                    entry.target.classList.add('modern-animate-slide-in-left');
                } else if (entry.target.classList.contains('stats-card')) {
                    entry.target.classList.add('modern-animate-bounce-in');
                } else {
                    entry.target.classList.add('modern-animate-fade-in-up');
                }
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe various elements
    const elementsToObserve = document.querySelectorAll(
        '.modern-feature-card, .business-card, .feedback-card, .stats-card, .card, .modern-stat-card'
    );
    elementsToObserve.forEach(element => {
        observer.observe(element);
    });
    
    // Setup staggered animations for lists
    const staggeredElements = document.querySelectorAll('.stagger-animation');
    staggeredElements.forEach(container => {
        const children = container.children;
        Array.from(children).forEach((child, index) => {
            child.style.animationDelay = `${index * 0.1}s`;
        });
    });
}

function setupModernForms() {
    // Enhanced form interactions
    const inputs = document.querySelectorAll('.form-control, .modern-input');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('focused');
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.classList.remove('focused');
        });
    });
    
    // Password toggle functionality
    const passwordToggles = document.querySelectorAll('[data-password-toggle]');
    passwordToggles.forEach(toggle => {
        toggle.addEventListener('click', function() {
            const input = this.parentElement.querySelector('input');
            const icon = this.querySelector('i');
            
            if (input.type === 'password') {
                input.type = 'text';
                icon.classList.remove('fa-eye');
                icon.classList.add('fa-eye-slash');
            } else {
                input.type = 'password';
                icon.classList.remove('fa-eye-slash');
                icon.classList.add('fa-eye');
            }
        });
    });
}

// Modern toast notification system - XSS safe
function showToast(message, type = 'info', duration = 5000) {
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    
    // Create content safely without innerHTML
    const content = document.createElement('div');
    content.className = 'toast-content';
    
    const icon = document.createElement('i');
    icon.className = `fas fa-${getToastIcon(type)}`;
    content.appendChild(icon);
    
    const messageSpan = document.createElement('span');
    messageSpan.textContent = message; // Use textContent instead of innerHTML
    content.appendChild(messageSpan);
    
    const closeButton = document.createElement('button');
    closeButton.className = 'toast-close';
    closeButton.addEventListener('click', () => toast.remove());
    
    const closeIcon = document.createElement('i');
    closeIcon.className = 'fas fa-times';
    closeButton.appendChild(closeIcon);
    
    toast.appendChild(content);
    toast.appendChild(closeButton);
    
    // Add toast styles
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: var(--radius-lg);
        padding: 1rem 1.5rem;
        box-shadow: var(--shadow-lg);
        z-index: 1050;
        max-width: 400px;
        transform: translateX(400px);
        transition: transform 0.3s ease;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
    `;
    
    // Add border color based on type
    const colors = {
        success: 'var(--success-color)',
        error: 'var(--danger-color)',
        warning: 'var(--warning-color)',
        info: 'var(--info-color)'
    };
    
    toast.style.borderLeft = `4px solid ${colors[type] || colors.info}`;
    
    document.body.appendChild(toast);
    
    // Animate in
    setTimeout(() => {
        toast.style.transform = 'translateX(0)';
    }, 100);
    
    // Auto remove
    setTimeout(() => {
        toast.style.transform = 'translateX(400px)';
        setTimeout(() => {
            if (toast.parentElement) {
                toast.remove();
            }
        }, 300);
    }, duration);
}

function getToastIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || icons.info;
}

// Modern loading states
function showLoading(element, text = 'Loading...') {
    const originalContent = element.innerHTML;
    element.innerHTML = `
        <span class="spinner-border spinner-border-sm me-2"></span>
        ${text}
    `;
    element.disabled = true;
    
    return function hideLoading() {
        element.innerHTML = originalContent;
        element.disabled = false;
    };
}

// Enhanced search functionality
function setupModernSearch() {
    const searchInputs = document.querySelectorAll('.modern-search-input');
    
    searchInputs.forEach(input => {
        let searchTimeout;
        
        input.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.trim();
            
            if (query.length > 2) {
                searchTimeout = setTimeout(() => {
                    performSearch(query, this);
                }, 300);
            } else {
                clearSearchResults(this);
            }
        });
    });
}

function performSearch(query, input) {
    // This would be implemented based on your specific search needs
    console.log('Searching for:', query);
}

function clearSearchResults(input) {
    // Clear search results
    const resultsContainer = input.parentElement.querySelector('.search-results');
    if (resultsContainer) {
        resultsContainer.remove();
    }
}

// Modern modal system - XSS safe
function showModal(title, content, options = {}) {
    const modal = document.createElement('div');
    modal.className = 'modern-modal';
    
    // Create backdrop
    const backdrop = document.createElement('div');
    backdrop.className = 'modern-modal-backdrop';
    
    // Create modal content
    const modalContent = document.createElement('div');
    modalContent.className = 'modern-modal-content';
    
    // Create header
    const header = document.createElement('div');
    header.className = 'modern-modal-header';
    
    const titleElement = document.createElement('h3');
    titleElement.className = 'modern-modal-title';
    titleElement.textContent = title; // Use textContent for safety
    
    const closeButton = document.createElement('button');
    closeButton.className = 'modern-modal-close';
    closeButton.addEventListener('click', () => modal.remove());
    
    const closeIcon = document.createElement('i');
    closeIcon.className = 'fas fa-times';
    closeButton.appendChild(closeIcon);
    
    header.appendChild(titleElement);
    header.appendChild(closeButton);
    
    // Create body
    const body = document.createElement('div');
    body.className = 'modern-modal-body';
    body.textContent = content; // Use textContent for safety
    
    modalContent.appendChild(header);
    modalContent.appendChild(body);
    
    // Add footer if provided
    if (options.footer) {
        const footer = document.createElement('div');
        footer.className = 'modern-modal-footer';
        footer.textContent = options.footer; // Use textContent for safety
        modalContent.appendChild(footer);
    }
    
    modal.appendChild(backdrop);
    modal.appendChild(modalContent);
    
    // Add modal styles
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        z-index: 1050;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 1rem;
    `;
    
    const backdropElement = modal.querySelector('.modern-modal-backdrop');
    backdropElement.style.cssText = `
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(4px);
    `;
    
    const contentElement = modal.querySelector('.modern-modal-content');
    contentElement.style.cssText = `
        background: var(--bg-card);
        border-radius: var(--radius-xl);
        box-shadow: var(--shadow-2xl);
        max-width: 500px;
        width: 100%;
        max-height: 90vh;
        overflow-y: auto;
        position: relative;
        z-index: 1;
    `;
    
    document.body.appendChild(modal);
    
    // Animate in
    contentElement.style.transform = 'scale(0.9)';
    contentElement.style.opacity = '0';
    
    setTimeout(() => {
        contentElement.style.transition = 'all 0.3s ease';
        contentElement.style.transform = 'scale(1)';
        contentElement.style.opacity = '1';
    }, 100);
    
    // Close on backdrop click
    backdropElement.addEventListener('click', () => {
        modal.remove();
    });
    
    return modal;
}

// Advanced Interactive Features
function setupAdvancedInteractions() {
    // Magnetic effect for buttons and cards
    setupMagneticEffect();
    
    // Parallax scrolling effect
    setupParallaxEffect();
    
    // Text reveal animations
    setupTextReveal();
    
    // Particle background effect
    setupParticleBackground();
    
    // Ripple effect for buttons
    setupRippleEffect();
    
    // Scroll-triggered animations
    setupScrollAnimations();
    
    // Interactive hover effects
    setupInteractiveHovers();
}

function setupMagneticEffect() {
    const magneticElements = document.querySelectorAll('.magnetic, .btn, .card');
    
    magneticElements.forEach(element => {
        element.addEventListener('mousemove', function(e) {
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;
            
            const distance = Math.sqrt(x * x + y * y);
            const maxDistance = 50;
            
            if (distance < maxDistance) {
                const force = (maxDistance - distance) / maxDistance;
                const moveX = x * force * 0.1;
                const moveY = y * force * 0.1;
                
                this.style.transform = `translate(${moveX}px, ${moveY}px) scale(1.05)`;
            }
        });
        
        element.addEventListener('mouseleave', function() {
            this.style.transform = 'translate(0, 0) scale(1)';
        });
    });
}

function setupParallaxEffect() {
    const parallaxElements = document.querySelectorAll('.parallax-element');
    
    window.addEventListener('scroll', () => {
        const scrolled = window.pageYOffset;
        
        parallaxElements.forEach(element => {
            const rate = scrolled * -0.5;
            element.style.transform = `translateY(${rate}px)`;
        });
    });
}

function setupTextReveal() {
    const textElements = document.querySelectorAll('.text-reveal');
    
    textElements.forEach(element => {
        const text = element.textContent;
        element.innerHTML = '';
        
        for (let i = 0; i < text.length; i++) {
            const span = document.createElement('span');
            span.textContent = text[i];
            span.style.animationDelay = `${i * 0.05}s`;
            element.appendChild(span);
        }
    });
}

function setupParticleBackground() {
    const particleContainers = document.querySelectorAll('.particle-bg');
    
    particleContainers.forEach(container => {
        for (let i = 0; i < 20; i++) {
            const particle = document.createElement('div');
            particle.style.cssText = `
                position: absolute;
                width: 4px;
                height: 4px;
                background: rgba(99, 102, 241, 0.3);
                border-radius: 50%;
                left: ${Math.random() * 100}%;
                top: ${Math.random() * 100}%;
                animation: particleFloat ${5 + Math.random() * 10}s ease-in-out infinite;
                animation-delay: ${Math.random() * 5}s;
            `;
            container.appendChild(particle);
        }
    });
}

function setupRippleEffect() {
    const rippleElements = document.querySelectorAll('.ripple, .btn');
    
    rippleElements.forEach(element => {
        element.addEventListener('click', function(e) {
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
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
}

function setupScrollAnimations() {
    let ticking = false;
    
    function updateScrollAnimations() {
        const scrolled = window.pageYOffset;
        const rate = scrolled * -0.5;
        
        // Update elements based on scroll position
        const scrollElements = document.querySelectorAll('[data-scroll-speed]');
        scrollElements.forEach(element => {
            const speed = parseFloat(element.dataset.scrollSpeed) || 0.5;
            element.style.transform = `translateY(${scrolled * speed}px)`;
        });
        
        ticking = false;
    }
    
    window.addEventListener('scroll', () => {
        if (!ticking) {
            requestAnimationFrame(updateScrollAnimations);
            ticking = true;
        }
    });
}

function setupInteractiveHovers() {
    // Add interactive hover effects to cards
    const interactiveCards = document.querySelectorAll('.card, .business-card, .feedback-card');
    
    interactiveCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
            this.style.boxShadow = '0 20px 40px rgba(0, 0, 0, 0.1)';
            
            // Add glow effect
            this.style.boxShadow += ', 0 0 20px rgba(99, 102, 241, 0.3)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
            this.style.boxShadow = '0 4px 6px rgba(0, 0, 0, 0.1)';
        });
    });
    
    // Tilt effects removed for better usability
}

// Add CSS for ripple animation
const modernStyle = document.createElement('style');
modernStyle.textContent = `
    @keyframes ripple {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
`;
document.head.appendChild(modernStyle);

// Initialize advanced interactions when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    setupAdvancedInteractions();
});

// Export functions for global use
window.showToast = showToast;
window.showLoading = showLoading;
window.showModal = showModal;
window.setupAdvancedInteractions = setupAdvancedInteractions;
