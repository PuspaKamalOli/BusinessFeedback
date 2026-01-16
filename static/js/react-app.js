// Modern React UI Components for BusinessFeedback
// Enhanced UI/UX with modern design patterns

class ModernUI {
    constructor() {
        this.init();
    }

    init() {
        this.setupModernStyling();
        this.createReactComponents();
        this.initializeInteractions();
    }

    setupModernStyling() {
        // Add modern CSS variables and utilities
        const reactStyle = document.createElement('style');
        reactStyle.textContent = `
            /* Modern Design System */
            :root {
                /* Enhanced Color Palette */
                --primary-50: #eef2ff;
                --primary-100: #e0e7ff;
                --primary-200: #c7d2fe;
                --primary-300: #a5b4fc;
                --primary-400: #818cf8;
                --primary-500: #6366f1;
                --primary-600: #4f46e5;
                --primary-700: #4338ca;
                --primary-800: #3730a3;
                --primary-900: #312e81;
                
                --gray-50: #f9fafb;
                --gray-100: #f3f4f6;
                --gray-200: #e5e7eb;
                --gray-300: #d1d5db;
                --gray-400: #9ca3af;
                --gray-500: #6b7280;
                --gray-600: #4b5563;
                --gray-700: #374151;
                --gray-800: #1f2937;
                --gray-900: #111827;
                
                /* Modern Spacing */
                --space-1: 0.25rem;
                --space-2: 0.5rem;
                --space-3: 0.75rem;
                --space-4: 1rem;
                --space-5: 1.25rem;
                --space-6: 1.5rem;
                --space-8: 2rem;
                --space-10: 2.5rem;
                --space-12: 3rem;
                --space-16: 4rem;
                --space-20: 5rem;
                
                /* Modern Shadows */
                --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
                --shadow: 0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1);
                --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
                --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
                --shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1);
                --shadow-2xl: 0 25px 50px -12px rgb(0 0 0 / 0.25);
                
                /* Modern Border Radius */
                --radius-sm: 0.125rem;
                --radius: 0.25rem;
                --radius-md: 0.375rem;
                --radius-lg: 0.5rem;
                --radius-xl: 0.75rem;
                --radius-2xl: 1rem;
                --radius-3xl: 1.5rem;
                --radius-full: 9999px;
                
                /* Modern Typography */
                --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                --font-mono: 'Fira Code', 'Monaco', 'Cascadia Code', monospace;
                
                /* Modern Transitions */
                --transition-fast: 150ms ease-in-out;
                --transition-normal: 300ms ease-in-out;
                --transition-slow: 500ms ease-in-out;
            }

            /* Modern Utility Classes */
            .modern-container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 0 var(--space-4);
            }

            .modern-card {
                background: white;
                border-radius: var(--radius-xl);
                box-shadow: var(--shadow-lg);
                border: 1px solid var(--gray-200);
                transition: all var(--transition-normal);
                overflow: hidden;
            }

            .modern-card:hover {
                box-shadow: var(--shadow-xl);
                transform: translateY(-2px);
            }

            .modern-button {
                display: inline-flex;
                align-items: center;
                justify-content: center;
                gap: var(--space-2);
                padding: var(--space-3) var(--space-6);
                border-radius: var(--radius-lg);
                font-weight: 600;
                font-size: 0.875rem;
                line-height: 1.25rem;
                transition: all var(--transition-fast);
                border: none;
                cursor: pointer;
                text-decoration: none;
                position: relative;
                overflow: hidden;
            }

            .modern-button::before {
                content: '';
                position: absolute;
                top: 0;
                left: -100%;
                width: 100%;
                height: 100%;
                background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
                transition: left var(--transition-slow);
            }

            .modern-button:hover::before {
                left: 100%;
            }

            .modern-button-primary {
                background: linear-gradient(135deg, var(--primary-600), var(--primary-700));
                color: white;
                box-shadow: var(--shadow-md);
            }

            .modern-button-primary:hover {
                background: linear-gradient(135deg, var(--primary-700), var(--primary-800));
                transform: translateY(-1px);
                box-shadow: var(--shadow-lg);
            }

            .modern-button-secondary {
                background: var(--gray-100);
                color: var(--gray-900);
                border: 1px solid var(--gray-300);
            }

            .modern-button-secondary:hover {
                background: var(--gray-200);
                border-color: var(--gray-400);
            }

            .modern-input {
                width: 100%;
                padding: var(--space-3) var(--space-4);
                border: 2px solid var(--gray-300);
                border-radius: var(--radius-lg);
                font-size: 1rem;
                transition: all var(--transition-fast);
                background: white;
            }

            .modern-input:focus {
                outline: none;
                border-color: var(--primary-500);
                box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
            }

            .modern-input::placeholder {
                color: var(--gray-500);
            }

            .modern-badge {
                display: inline-flex;
                align-items: center;
                padding: var(--space-1) var(--space-3);
                border-radius: var(--radius-full);
                font-size: 0.75rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }

            .modern-badge-success {
                background: #dcfce7;
                color: #166534;
            }

            .modern-badge-warning {
                background: #fef3c7;
                color: #92400e;
            }

            .modern-badge-danger {
                background: #fee2e2;
                color: #991b1b;
            }

            .modern-badge-info {
                background: #dbeafe;
                color: #1e40af;
            }

            .modern-grid {
                display: grid;
                gap: var(--space-6);
            }

            .modern-grid-2 {
                grid-template-columns: repeat(2, 1fr);
            }

            .modern-grid-3 {
                grid-template-columns: repeat(3, 1fr);
            }

            .modern-grid-4 {
                grid-template-columns: repeat(4, 1fr);
            }

            .modern-flex {
                display: flex;
            }

            .modern-flex-col {
                flex-direction: column;
            }

            .modern-items-center {
                align-items: center;
            }

            .modern-justify-center {
                justify-content: center;
            }

            .modern-justify-between {
                justify-content: space-between;
            }

            .modern-gap-2 {
                gap: var(--space-2);
            }

            .modern-gap-4 {
                gap: var(--space-4);
            }

            .modern-gap-6 {
                gap: var(--space-6);
            }

            .modern-text-center {
                text-align: center;
            }

            .modern-text-lg {
                font-size: 1.125rem;
                line-height: 1.75rem;
            }

            .modern-text-xl {
                font-size: 1.25rem;
                line-height: 1.75rem;
            }

            .modern-text-2xl {
                font-size: 1.5rem;
                line-height: 2rem;
            }

            .modern-text-3xl {
                font-size: 1.875rem;
                line-height: 2.25rem;
            }

            .modern-text-4xl {
                font-size: 2.25rem;
                line-height: 2.5rem;
            }

            .modern-font-bold {
                font-weight: 700;
            }

            .modern-font-semibold {
                font-weight: 600;
            }

            .modern-text-gray-600 {
                color: var(--gray-600);
            }

            .modern-text-gray-700 {
                color: var(--gray-700);
            }

            .modern-text-gray-900 {
                color: var(--gray-900);
            }

            .modern-mb-4 {
                margin-bottom: var(--space-4);
            }

            .modern-mb-6 {
                margin-bottom: var(--space-6);
            }

            .modern-mb-8 {
                margin-bottom: var(--space-8);
            }

            .modern-mt-4 {
                margin-top: var(--space-4);
            }

            .modern-mt-6 {
                margin-top: var(--space-6);
            }

            .modern-mt-8 {
                margin-top: var(--space-8);
            }

            .modern-p-4 {
                padding: var(--space-4);
            }

            .modern-p-6 {
                padding: var(--space-6);
            }

            .modern-p-8 {
                padding: var(--space-8);
            }

            .modern-px-4 {
                padding-left: var(--space-4);
                padding-right: var(--space-4);
            }

            .modern-py-4 {
                padding-top: var(--space-4);
                padding-bottom: var(--space-4);
            }

            .modern-py-6 {
                padding-top: var(--space-6);
                padding-bottom: var(--space-6);
            }

            .modern-py-8 {
                padding-top: var(--space-8);
                padding-bottom: var(--space-8);
            }

            /* Modern Animations */
            @keyframes fadeInUp {
                from {
                    opacity: 0;
                    transform: translateY(30px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            @keyframes fadeInLeft {
                from {
                    opacity: 0;
                    transform: translateX(-30px);
                }
                to {
                    opacity: 1;
                    transform: translateX(0);
                }
            }

            @keyframes fadeInRight {
                from {
                    opacity: 0;
                    transform: translateX(30px);
                }
                to {
                    opacity: 1;
                    transform: translateX(0);
                }
            }

            @keyframes scaleIn {
                from {
                    opacity: 0;
                    transform: scale(0.9);
                }
                to {
                    opacity: 1;
                    transform: scale(1);
                }
            }

            @keyframes pulse {
                0%, 100% {
                    opacity: 1;
                }
                50% {
                    opacity: 0.5;
                }
            }

            @keyframes bounce {
                0%, 100% {
                    transform: translateY(-25%);
                    animation-timing-function: cubic-bezier(0.8, 0, 1, 1);
                }
                50% {
                    transform: none;
                    animation-timing-function: cubic-bezier(0, 0, 0.2, 1);
                }
            }

            .modern-animate-fade-in-up {
                animation: fadeInUp 0.6s ease-out;
            }

            .modern-animate-fade-in-left {
                animation: fadeInLeft 0.6s ease-out;
            }

            .modern-animate-fade-in-right {
                animation: fadeInRight 0.6s ease-out;
            }

            .modern-animate-scale-in {
                animation: scaleIn 0.4s ease-out;
            }

            .modern-animate-pulse {
                animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
            }

            .modern-animate-bounce {
                animation: bounce 1s infinite;
            }

            /* Modern Responsive Design */
            @media (max-width: 1024px) {
                .modern-login-container {
                    grid-template-columns: 1fr;
                    gap: var(--space-8);
                }
                
                .modern-hero-section .modern-grid-2 {
                    grid-template-columns: 1fr;
                    text-align: center;
                }
                
                .modern-hero-title {
                    font-size: 2.5rem !important;
                }
            }

            @media (max-width: 768px) {
                .modern-grid-2,
                .modern-grid-3,
                .modern-grid-4 {
                    grid-template-columns: 1fr;
                }
                
                .modern-container {
                    padding: 0 var(--space-4);
                }
                
                .modern-text-4xl {
                    font-size: 1.875rem;
                    line-height: 2.25rem;
                }
                
                .modern-text-3xl {
                    font-size: 1.5rem;
                    line-height: 2rem;
                }
                
                .modern-hero-title {
                    font-size: 2rem !important;
                }
                
                .modern-hero-subtitle {
                    font-size: 1rem !important;
                }
                
                .modern-features-grid {
                    grid-template-columns: 1fr !important;
                    gap: var(--space-6) !important;
                }
                
                .modern-stats-grid {
                    grid-template-columns: 1fr !important;
                    gap: var(--space-4) !important;
                }
            }

            @media (max-width: 640px) {
                .modern-button {
                    width: 100%;
                    justify-content: center;
                }
                
                .modern-flex {
                    flex-direction: column;
                }
                
                .modern-login-page {
                    padding: var(--space-2);
                }
                
                .modern-login-card {
                    padding: var(--space-6) !important;
                }
                
                .modern-hero-actions {
                    flex-direction: column !important;
                    align-items: center !important;
                }
                
                .modern-hero-actions .modern-button {
                    width: 100%;
                    max-width: 300px;
                }
            }

            @media (max-width: 480px) {
                .modern-hero-title {
                    font-size: 1.75rem !important;
                }
                
                .modern-text-2xl {
                    font-size: 1.25rem !important;
                }
                
                .modern-feature-card {
                    padding: var(--space-6) !important;
                }
                
                .modern-stat-card {
                    padding: var(--space-4) !important;
                }
            }

            /* Modern Dark Mode */
            [data-bs-theme="dark"] {
                --gray-50: #1f2937;
                --gray-100: #374151;
                --gray-200: #4b5563;
                --gray-300: #6b7280;
                --gray-400: #9ca3af;
                --gray-500: #d1d5db;
                --gray-600: #e5e7eb;
                --gray-700: #f3f4f6;
                --gray-800: #f9fafb;
                --gray-900: #ffffff;
            }

            [data-bs-theme="dark"] .modern-card {
                background: var(--gray-100);
                border-color: var(--gray-200);
            }

            [data-bs-theme="dark"] .modern-input {
                background: var(--gray-100);
                border-color: var(--gray-300);
                color: var(--gray-800);
            }

            [data-bs-theme="dark"] .modern-input:focus {
                border-color: var(--primary-400);
            }

            [data-bs-theme="dark"] .modern-button-secondary {
                background: var(--gray-200);
                color: var(--gray-800);
                border-color: var(--gray-300);
            }

            [data-bs-theme="dark"] .modern-button-secondary:hover {
                background: var(--gray-300);
                border-color: var(--gray-400);
            }
        `;
        document.head.appendChild(reactStyle);
    }

    createReactComponents() {
        // Create modern React-like components using vanilla JS
        this.createModernCard = this.createModernCard.bind(this);
        this.createModernButton = this.createModernButton.bind(this);
        this.createModernInput = this.createModernInput.bind(this);
        this.createModernBadge = this.createModernBadge.bind(this);
        this.createModernModal = this.createModernModal.bind(this);
        this.createModernToast = this.createModernToast.bind(this);
    }

    createModernCard(options = {}) {
        const {
            title = '',
            content = '',
            image = '',
            actions = [],
            className = '',
            animation = 'fade-in-up'
        } = options;

        const card = document.createElement('div');
        card.className = `modern-card modern-animate-${animation} ${className}`;
        
        let cardHTML = '';
        
        if (image) {
            cardHTML += `
                <div class="modern-card-image" style="height: 200px; background: url('${image}') center/cover; border-radius: var(--radius-xl) var(--radius-xl) 0 0;"></div>
            `;
        }
        
        cardHTML += `
            <div class="modern-p-6">
                ${title ? `<h3 class="modern-text-xl modern-font-semibold modern-text-gray-900 modern-mb-4">${title}</h3>` : ''}
                <div class="modern-text-gray-600 modern-mb-4">${content}</div>
                ${actions.length > 0 ? `
                    <div class="modern-flex modern-gap-2">
                        ${actions.map(action => `
                            <button class="modern-button ${action.variant || 'modern-button-primary'}" 
                                    onclick="${action.onClick || ''}">
                                ${action.icon ? `<i class="${action.icon}"></i>` : ''}
                                ${action.text}
                            </button>
                        `).join('')}
                    </div>
                ` : ''}
            </div>
        `;
        
        card.innerHTML = cardHTML;
        return card;
    }

    createModernButton(options = {}) {
        const {
            text = 'Button',
            variant = 'modern-button-primary',
            icon = '',
            onClick = '',
            className = '',
            disabled = false
        } = options;

        const button = document.createElement('button');
        button.className = `modern-button ${variant} ${className}`;
        button.disabled = disabled;
        if (onClick) button.setAttribute('onclick', onClick);
        
        button.innerHTML = `
            ${icon ? `<i class="${icon}"></i>` : ''}
            ${text}
        `;
        
        return button;
    }

    createModernInput(options = {}) {
        const {
            type = 'text',
            placeholder = '',
            value = '',
            name = '',
            id = '',
            className = '',
            required = false
        } = options;

        const input = document.createElement('input');
        input.type = type;
        input.className = `modern-input ${className}`;
        input.placeholder = placeholder;
        input.value = value;
        input.name = name;
        input.id = id;
        input.required = required;
        
        return input;
    }

    createModernBadge(options = {}) {
        const {
            text = '',
            variant = 'modern-badge-info',
            className = ''
        } = options;

        const badge = document.createElement('span');
        badge.className = `modern-badge ${variant} ${className}`;
        badge.textContent = text;
        
        return badge;
    }

    createModernModal(options = {}) {
        const {
            title = '',
            content = '',
            actions = [],
            size = 'medium',
            className = ''
        } = options;

        const modal = document.createElement('div');
        modal.className = `modern-modal ${className}`;
        modal.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1000;
            opacity: 0;
            visibility: hidden;
            transition: all var(--transition-normal);
        `;

        const modalContent = document.createElement('div');
        modalContent.className = 'modern-card';
        modalContent.style.cssText = `
            max-width: ${size === 'large' ? '800px' : size === 'small' ? '400px' : '600px'};
            width: 90%;
            max-height: 90vh;
            overflow-y: auto;
            transform: scale(0.9);
            transition: transform var(--transition-normal);
        `;

        modalContent.innerHTML = `
            <div class="modern-p-6">
                <div class="modern-flex modern-justify-between modern-items-center modern-mb-6">
                    <h2 class="modern-text-2xl modern-font-bold modern-text-gray-900">${title}</h2>
                    <button class="modern-button modern-button-secondary" onclick="this.closest('.modern-modal').remove()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div class="modern-text-gray-600 modern-mb-6">${content}</div>
                ${actions.length > 0 ? `
                    <div class="modern-flex modern-gap-2 modern-justify-end">
                        ${actions.map(action => `
                            <button class="modern-button ${action.variant || 'modern-button-primary'}" 
                                    onclick="${action.onClick || ''}">
                                ${action.icon ? `<i class="${action.icon}"></i>` : ''}
                                ${action.text}
                            </button>
                        `).join('')}
                    </div>
                ` : ''}
            </div>
        `;

        modal.appendChild(modalContent);
        
        // Show modal with animation
        setTimeout(() => {
            modal.style.opacity = '1';
            modal.style.visibility = 'visible';
            modalContent.style.transform = 'scale(1)';
        }, 10);

        return modal;
    }

    createModernToast(options = {}) {
        const {
            message = '',
            type = 'info',
            duration = 5000,
            position = 'top-right'
        } = options;

        const toast = document.createElement('div');
        toast.className = `modern-toast modern-toast-${type}`;
        toast.style.cssText = `
            position: fixed;
            ${position.includes('top') ? 'top: 20px;' : 'bottom: 20px;'}
            ${position.includes('right') ? 'right: 20px;' : 'left: 20px;'}
            background: white;
            border-radius: var(--radius-lg);
            box-shadow: var(--shadow-xl);
            padding: var(--space-4);
            max-width: 400px;
            z-index: 1001;
            transform: translateX(${position.includes('right') ? '100%' : '-100%'});
            transition: transform var(--transition-normal);
            border-left: 4px solid var(--primary-500);
        `;

        const typeColors = {
            success: '#10b981',
            error: '#ef4444',
            warning: '#f59e0b',
            info: '#3b82f6'
        };

        toast.style.borderLeftColor = typeColors[type] || typeColors.info;

        toast.innerHTML = `
            <div class="modern-flex modern-items-center modern-gap-3">
                <div class="modern-toast-icon">
                    <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : type === 'warning' ? 'exclamation-triangle' : 'info-circle'}"></i>
                </div>
                <div class="modern-flex-1">
                    <p class="modern-text-gray-900 modern-font-semibold">${message}</p>
                </div>
                <button class="modern-button modern-button-secondary" onclick="this.closest('.modern-toast').remove()">
                    <i class="fas fa-times"></i>
                </button>
            </div>
        `;

        document.body.appendChild(toast);

        // Show toast with animation
        setTimeout(() => {
            toast.style.transform = 'translateX(0)';
        }, 10);

        // Auto remove
        if (duration > 0) {
            setTimeout(() => {
                toast.style.transform = `translateX(${position.includes('right') ? '100%' : '-100%'})`;
                setTimeout(() => toast.remove(), 300);
            }, duration);
        }

        return toast;
    }

    initializeInteractions() {
        // Add modern interactions and animations
        this.setupScrollAnimations();
        this.setupHoverEffects();
        this.setupFormEnhancements();
        this.setupKeyboardShortcuts();
    }

    setupScrollAnimations() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('modern-animate-fade-in-up');
                }
            });
        }, observerOptions);

        // Observe all cards and sections
        document.querySelectorAll('.modern-card, .card, section').forEach(el => {
            observer.observe(el);
        });
    }

    setupHoverEffects() {
        // Add ripple effect to buttons
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('modern-button') || e.target.closest('.modern-button')) {
                const button = e.target.classList.contains('modern-button') ? e.target : e.target.closest('.modern-button');
                this.createRippleEffect(button, e);
            }
        });
    }

    createRippleEffect(button, event) {
        const ripple = document.createElement('span');
        const rect = button.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = event.clientX - rect.left - size / 2;
        const y = event.clientY - rect.top - size / 2;

        ripple.style.cssText = `
            position: absolute;
            width: ${size}px;
            height: ${size}px;
            left: ${x}px;
            top: ${y}px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: scale(0);
            animation: ripple 0.6s linear;
            pointer-events: none;
        `;

        button.style.position = 'relative';
        button.style.overflow = 'hidden';
        button.appendChild(ripple);

        setTimeout(() => ripple.remove(), 600);
    }

    setupFormEnhancements() {
        // Enhanced form validation and styling
        document.querySelectorAll('input, textarea, select').forEach(input => {
            input.addEventListener('focus', () => {
                input.parentElement.classList.add('modern-focused');
            });

            input.addEventListener('blur', () => {
                input.parentElement.classList.remove('modern-focused');
            });

            input.addEventListener('input', () => {
                if (input.value) {
                    input.classList.add('modern-has-value');
                } else {
                    input.classList.remove('modern-has-value');
                }
            });
        });
    }

    setupKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            // Ctrl/Cmd + K for search
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                this.createModernToast({
                    message: 'Search shortcut activated!',
                    type: 'info'
                });
            }

            // Escape to close modals
            if (e.key === 'Escape') {
                document.querySelectorAll('.modern-modal').forEach(modal => modal.remove());
            }
        });
    }

    // Utility methods
    showToast(message, type = 'info', duration = 5000) {
        return this.createModernToast({ message, type, duration });
    }

    showModal(options) {
        const modal = this.createModernModal(options);
        document.body.appendChild(modal);
        return modal;
    }

    hideModal(modal) {
        if (modal && modal.parentElement) {
            modal.remove();
        }
    }
}

// Initialize Modern UI when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.ModernUI = new ModernUI();
    
    // Add ripple animation keyframes
    const reactAppStyle = document.createElement('style');
    reactAppStyle.textContent = `
        @keyframes ripple {
            to {
                transform: scale(4);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(reactAppStyle);
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = ModernUI;
}
