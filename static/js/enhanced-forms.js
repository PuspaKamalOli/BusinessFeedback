// Enhanced Form Interactions for BusinessFeedback
document.addEventListener('DOMContentLoaded', function() {
    setupEnhancedForms();
    setupFormValidation();
    setupFormAnimations();
    setupInteractiveInputs();
});

function setupEnhancedForms() {
    // Add floating labels
    setupFloatingLabels();
    
    // Add input animations
    setupInputAnimations();
    
    // Add form progress indicators
    setupFormProgress();
    
    // Add auto-save functionality
    setupAutoSave();
    
    // Add form submission animations
    setupFormSubmissionAnimations();
}

function setupFloatingLabels() {
    const formGroups = document.querySelectorAll('.form-group, .mb-3');
    
    formGroups.forEach(group => {
        const input = group.querySelector('input, textarea, select');
        const label = group.querySelector('label');
        
        if (input && label) {
            // Create floating label effect
            input.addEventListener('focus', function() {
                label.classList.add('floating-label-active');
                group.classList.add('form-group-focused');
            });
            
            input.addEventListener('blur', function() {
                if (!this.value) {
                    label.classList.remove('floating-label-active');
                    group.classList.remove('form-group-focused');
                }
            });
            
            // Check if input has value on load
            if (input.value) {
                label.classList.add('floating-label-active');
                group.classList.add('form-group-focused');
            }
        }
    });
}

function setupInputAnimations() {
    const inputs = document.querySelectorAll('input, textarea, select');
    
    inputs.forEach(input => {
        // Add typing animation
        input.addEventListener('input', function() {
            this.classList.add('typing');
            clearTimeout(this.typingTimeout);
            
            this.typingTimeout = setTimeout(() => {
                this.classList.remove('typing');
            }, 1000);
        });
        
        // Add focus animations
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('input-focused');
            this.classList.add('input-glow');
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.classList.remove('input-focused');
            this.classList.remove('input-glow');
        });
        
        // Add validation animations
        input.addEventListener('invalid', function() {
            this.classList.add('input-error');
            this.parentElement.classList.add('form-group-error');
            
            // Shake animation
            this.style.animation = 'shake 0.5s ease-in-out';
            setTimeout(() => {
                this.style.animation = '';
            }, 500);
        });
        
        input.addEventListener('input', function() {
            if (this.checkValidity()) {
                this.classList.remove('input-error');
                this.parentElement.classList.remove('form-group-error');
                this.classList.add('input-valid');
            } else {
                this.classList.remove('input-valid');
            }
        });
    });
}

function setupFormProgress() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');
        const progressBar = createProgressBar();
        form.insertBefore(progressBar, form.firstChild);
        
        inputs.forEach(input => {
            input.addEventListener('input', updateProgress);
            input.addEventListener('change', updateProgress);
        });
        
        function updateProgress() {
            const filledInputs = Array.from(inputs).filter(input => input.value.trim() !== '');
            const progress = (filledInputs.length / inputs.length) * 100;
            
            const progressFill = progressBar.querySelector('.progress-fill');
            progressFill.style.width = `${progress}%`;
            
            // Add completion animation
            if (progress === 100) {
                progressBar.classList.add('progress-complete');
                setTimeout(() => {
                    progressBar.classList.remove('progress-complete');
                }, 2000);
            }
        }
    });
}

function createProgressBar() {
    const progressContainer = document.createElement('div');
    progressContainer.className = 'form-progress';
    progressContainer.innerHTML = `
        <div class="progress-bar">
            <div class="progress-fill"></div>
        </div>
        <div class="progress-text">Form Progress: <span class="progress-percentage">0%</span></div>
    `;
    
    // Add styles
    progressContainer.style.cssText = `
        margin-bottom: 1rem;
        padding: 0.5rem;
        background: var(--bg-secondary);
        border-radius: var(--radius-md);
    `;
    
    const progressBar = progressContainer.querySelector('.progress-bar');
    progressBar.style.cssText = `
        width: 100%;
        height: 8px;
        background: var(--border-color);
        border-radius: 4px;
        overflow: hidden;
        margin-bottom: 0.5rem;
    `;
    
    const progressFill = progressContainer.querySelector('.progress-fill');
    progressFill.style.cssText = `
        height: 100%;
        background: linear-gradient(90deg, var(--primary-color), var(--accent-color));
        width: 0%;
        transition: width 0.3s ease;
        border-radius: 4px;
    `;
    
    const progressText = progressContainer.querySelector('.progress-text');
    progressText.style.cssText = `
        font-size: 0.875rem;
        color: var(--text-muted);
        text-align: center;
    `;
    
    return progressContainer;
}

function setupAutoSave() {
    const forms = document.querySelectorAll('form[data-autosave]');
    
    forms.forEach(form => {
        const inputs = form.querySelectorAll('input, textarea, select');
        let saveTimeout;
        
        inputs.forEach(input => {
            input.addEventListener('input', function() {
                clearTimeout(saveTimeout);
                saveTimeout = setTimeout(() => {
                    saveFormData(form);
                }, 2000);
            });
        });
        
        // Load saved data on page load
        loadFormData(form);
    });
}

function saveFormData(form) {
    const formData = new FormData(form);
    const data = {};
    
    for (let [key, value] of formData.entries()) {
        data[key] = value;
    }
    
    localStorage.setItem(`form_${form.id || 'default'}`, JSON.stringify(data));
    showAutoSaveIndicator();
}

function loadFormData(form) {
    const savedData = localStorage.getItem(`form_${form.id || 'default'}`);
    
    if (savedData) {
        const data = JSON.parse(savedData);
        
        Object.keys(data).forEach(key => {
            const input = form.querySelector(`[name="${key}"]`);
            if (input) {
                input.value = data[key];
                
                // Trigger change event to update UI
                input.dispatchEvent(new Event('change'));
            }
        });
    }
}

function showAutoSaveIndicator() {
    const indicator = document.createElement('div');
    indicator.className = 'autosave-indicator';
    indicator.textContent = 'Auto-saved';
    indicator.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: var(--accent-color);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: var(--radius-md);
        font-size: 0.875rem;
        z-index: 1000;
        opacity: 0;
        transform: translateX(100px);
        transition: all 0.3s ease;
    `;
    
    document.body.appendChild(indicator);
    
    // Animate in
    setTimeout(() => {
        indicator.style.opacity = '1';
        indicator.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        indicator.style.opacity = '0';
        indicator.style.transform = 'translateX(100px)';
        setTimeout(() => {
            indicator.remove();
        }, 300);
    }, 3000);
}

function setupFormSubmissionAnimations() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitButton = form.querySelector('button[type="submit"], input[type="submit"]');
            
            if (submitButton) {
                // Add loading animation
                submitButton.classList.add('submitting');
                submitButton.disabled = true;
                
                // Add loading text
                const originalText = submitButton.textContent;
                submitButton.textContent = 'Submitting...';
                
                // Add spinner
                const spinner = document.createElement('span');
                spinner.className = 'spinner-border spinner-border-sm me-2';
                submitButton.insertBefore(spinner, submitButton.firstChild);
                
                // Reset after 5 seconds (in case of no response)
                setTimeout(() => {
                    submitButton.classList.remove('submitting');
                    submitButton.disabled = false;
                    submitButton.textContent = originalText;
                    spinner.remove();
                }, 5000);
            }
        });
    });
}

function setupFormValidation() {
    // Real-time validation
    const inputs = document.querySelectorAll('input, textarea, select');
    
    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            validateField(this);
        });
        
        input.addEventListener('input', function() {
            // Clear previous validation
            clearFieldValidation(this);
            
            // Validate after a short delay
            clearTimeout(this.validationTimeout);
            this.validationTimeout = setTimeout(() => {
                validateField(this);
            }, 500);
        });
    });
}

function validateField(field) {
    const value = field.value.trim();
    const type = field.type;
    const required = field.hasAttribute('required');
    
    let isValid = true;
    let message = '';
    
    // Required validation
    if (required && !value) {
        isValid = false;
        message = 'This field is required';
    }
    
    // Email validation
    if (type === 'email' && value) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(value)) {
            isValid = false;
            message = 'Please enter a valid email address';
        }
    }
    
    // Password validation
    if (type === 'password' && value) {
        if (value.length < 8) {
            isValid = false;
            message = 'Password must be at least 8 characters long';
        }
    }
    
    // Phone validation
    if (type === 'tel' && value) {
        const phoneRegex = /^[\+]?[1-9][\d]{0,15}$/;
        if (!phoneRegex.test(value.replace(/\s/g, ''))) {
            isValid = false;
            message = 'Please enter a valid phone number';
        }
    }
    
    // Show validation result
    showFieldValidation(field, isValid, message);
    
    return isValid;
}

function showFieldValidation(field, isValid, message) {
    const formGroup = field.closest('.form-group, .mb-3');
    
    if (formGroup) {
        // Remove existing validation
        clearFieldValidation(field);
        
        // Add validation classes
        if (isValid) {
            formGroup.classList.add('form-group-valid');
            field.classList.add('input-valid');
        } else {
            formGroup.classList.add('form-group-error');
            field.classList.add('input-error');
            
            // Show error message
            const errorDiv = document.createElement('div');
            errorDiv.className = 'field-error-message';
            errorDiv.textContent = message;
            errorDiv.style.cssText = `
                color: var(--danger-color);
                font-size: 0.875rem;
                margin-top: 0.25rem;
                animation: slideDown 0.3s ease;
            `;
            
            formGroup.appendChild(errorDiv);
        }
    }
}

function clearFieldValidation(field) {
    const formGroup = field.closest('.form-group, .mb-3');
    
    if (formGroup) {
        formGroup.classList.remove('form-group-valid', 'form-group-error');
        field.classList.remove('input-valid', 'input-error');
        
        const errorMessage = formGroup.querySelector('.field-error-message');
        if (errorMessage) {
            errorMessage.remove();
        }
    }
}

function setupFormAnimations() {
    // Add CSS for form animations
    const formStyle = document.createElement('style');
    formStyle.textContent = `
        .form-group-focused .form-label {
            color: var(--primary-color);
            transform: translateY(-2px);
        }
        
        .input-focused {
            transform: scale(1.02);
        }
        
        .input-glow {
            box-shadow: 0 0 20px rgba(99, 102, 241, 0.3);
        }
        
        .input-valid {
            border-color: var(--accent-color);
            box-shadow: 0 0 10px rgba(16, 185, 129, 0.2);
        }
        
        .input-error {
            border-color: var(--danger-color);
            animation: shake 0.5s ease-in-out;
        }
        
        .form-group-valid {
            border-left: 3px solid var(--accent-color);
            padding-left: 0.5rem;
        }
        
        .form-group-error {
            border-left: 3px solid var(--danger-color);
            padding-left: 0.5rem;
        }
        
        .typing {
            border-color: var(--primary-color);
            box-shadow: 0 0 15px rgba(99, 102, 241, 0.2);
        }
        
        .submitting {
            opacity: 0.7;
            cursor: not-allowed;
        }
        
        .progress-complete .progress-fill {
            background: linear-gradient(90deg, var(--accent-color), #059669);
            animation: progressComplete 0.5s ease;
        }
        
        @keyframes progressComplete {
            0% { transform: scaleX(1); }
            50% { transform: scaleX(1.1); }
            100% { transform: scaleX(1); }
        }
        
        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .floating-label-active {
            transform: translateY(-1.5rem) scale(0.85);
            color: var(--primary-color);
        }
    `;
    document.head.appendChild(formStyle);
}

function setupInteractiveInputs() {
    // Add character counter for textareas
    const textareas = document.querySelectorAll('textarea[maxlength]');
    
    textareas.forEach(textarea => {
        const maxLength = parseInt(textarea.getAttribute('maxlength'));
        const counter = document.createElement('div');
        counter.className = 'character-counter';
        counter.style.cssText = `
            text-align: right;
            font-size: 0.875rem;
            color: var(--text-muted);
            margin-top: 0.25rem;
        `;
        
        textarea.parentNode.appendChild(counter);
        
        function updateCounter() {
            const remaining = maxLength - textarea.value.length;
            counter.textContent = `${textarea.value.length}/${maxLength}`;
            
            if (remaining < 10) {
                counter.style.color = 'var(--warning-color)';
            } else if (remaining < 0) {
                counter.style.color = 'var(--danger-color)';
            } else {
                counter.style.color = 'var(--text-muted)';
            }
        }
        
        textarea.addEventListener('input', updateCounter);
        updateCounter();
    });
    
    // Add password strength indicator
    const passwordInputs = document.querySelectorAll('input[type="password"]');
    
    passwordInputs.forEach(input => {
        const strengthIndicator = document.createElement('div');
        strengthIndicator.className = 'password-strength';
        strengthIndicator.style.cssText = `
            margin-top: 0.5rem;
            height: 4px;
            background: var(--border-color);
            border-radius: 2px;
            overflow: hidden;
        `;
        
        const strengthBar = document.createElement('div');
        strengthBar.className = 'strength-bar';
        strengthBar.style.cssText = `
            height: 100%;
            width: 0%;
            transition: all 0.3s ease;
            border-radius: 2px;
        `;
        
        strengthIndicator.appendChild(strengthBar);
        input.parentNode.appendChild(strengthIndicator);
        
        input.addEventListener('input', function() {
            const strength = calculatePasswordStrength(this.value);
            strengthBar.style.width = `${strength.percentage}%`;
            strengthBar.style.background = strength.color;
        });
    });
}

function calculatePasswordStrength(password) {
    let score = 0;
    
    if (password.length >= 8) score += 25;
    if (password.length >= 12) score += 25;
    if (/[a-z]/.test(password)) score += 10;
    if (/[A-Z]/.test(password)) score += 10;
    if (/[0-9]/.test(password)) score += 10;
    if (/[^A-Za-z0-9]/.test(password)) score += 20;
    
    let color = 'var(--danger-color)';
    if (score >= 50) color = 'var(--warning-color)';
    if (score >= 75) color = 'var(--accent-color)';
    
    return {
        percentage: score,
        color: color
    };
}

// Export functions for global use
window.setupEnhancedForms = setupEnhancedForms;
window.validateField = validateField;
window.showFieldValidation = showFieldValidation;
