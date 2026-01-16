// Modern Feedback Form Component
// Enhanced UI/UX for feedback submission

class ModernFeedbackForm {
    constructor() {
        this.selectedBusiness = null;
        this.rating = 0;
        this.init();
    }

    init() {
        this.createModernForm();
        this.setupEventListeners();
        this.loadBusinesses();
    }

    createModernForm() {
        const formContainer = document.getElementById('feedbackForm');
        if (!formContainer) return;

        // Replace the existing form with modern components
        formContainer.innerHTML = `
            <div class="modern-feedback-form">
                <!-- Business Selection -->
                <div class="modern-form-section modern-mb-8">
                    <h3 class="modern-text-xl modern-font-bold modern-text-gray-900 modern-mb-4">
                        <i class="fas fa-building modern-mr-2"></i>
                        Select Business
                    </h3>
                    <div class="modern-business-search-container">
                        <div class="modern-search-component" id="businessSearchComponent"></div>
                        <div class="modern-selected-business" id="selectedBusinessDisplay" style="display: none;">
                            <!-- Selected business will be displayed here -->
                        </div>
                    </div>
                </div>

                <!-- Rating Section -->
                <div class="modern-form-section modern-mb-8">
                    <h3 class="modern-text-xl modern-font-bold modern-text-gray-900 modern-mb-4">
                        <i class="fas fa-star modern-mr-2"></i>
                        Your Rating
                    </h3>
                    <div class="modern-rating-section modern-card" style="
                        padding: var(--space-6);
                        background: var(--gray-50);
                        border: 1px solid var(--gray-200);
                    ">
                        <div class="modern-rating-display modern-text-center modern-mb-4">
                            <div class="modern-rating-stars" id="ratingStars"></div>
                            <div class="modern-rating-text modern-mt-3">
                                <span class="modern-text-2xl modern-font-bold modern-text-gray-900" id="ratingValue">0</span>
                                <span class="modern-text-gray-600">/ 5</span>
                                <div class="modern-text-sm modern-text-gray-500 modern-mt-1" id="ratingDescription">
                                    Select a rating
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Comment Section -->
                <div class="modern-form-section modern-mb-8">
                    <h3 class="modern-text-xl modern-font-bold modern-text-gray-900 modern-mb-4">
                        <i class="fas fa-comment modern-mr-2"></i>
                        Your Feedback
                    </h3>
                    <div class="modern-comment-container">
                        <textarea class="modern-input" 
                                  id="comment" 
                                  rows="6" 
                                  placeholder="Share your detailed experience with this business..."
                                  maxlength="500"
                                  style="
                                      resize: vertical;
                                      min-height: 120px;
                                  "></textarea>
                        <div class="modern-flex modern-justify-between modern-items-center modern-mt-2">
                            <div class="modern-text-sm modern-text-gray-500">
                                <i class="fas fa-language modern-mr-1"></i>
                                Supports Nepali and English
                            </div>
                            <div class="modern-char-counter modern-text-sm" id="charCounter">
                                <span id="charCount">0</span>/500 characters
                            </div>
                        </div>
                    </div>
                </div>

                <!-- AI Features Preview -->
                <div class="modern-ai-preview modern-card modern-mb-8" style="
                    padding: var(--space-6);
                    background: linear-gradient(135deg, var(--primary-50), var(--primary-100));
                    border: 1px solid var(--primary-200);
                ">
                    <h4 class="modern-text-lg modern-font-semibold modern-text-gray-900 modern-mb-3">
                        <i class="fas fa-robot modern-mr-2"></i>
                        AI-Powered Analysis
                    </h4>
                    <p class="modern-text-sm modern-text-gray-600 modern-mb-4">
                        Your feedback will be automatically processed with:
                    </p>
                    <div class="modern-ai-features modern-grid modern-grid-3" style="gap: var(--space-4);">
                        <div class="modern-ai-feature modern-text-center">
                            <div class="modern-ai-icon modern-mb-2" style="
                                width: 40px;
                                height: 40px;
                                border-radius: 50%;
                                background: linear-gradient(135deg, var(--primary-500), var(--primary-600));
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                margin: 0 auto;
                                color: white;
                            ">
                                <i class="fas fa-language"></i>
                            </div>
                            <div class="modern-text-xs modern-text-gray-600">Translation</div>
                        </div>
                        <div class="modern-ai-feature modern-text-center">
                            <div class="modern-ai-icon modern-mb-2" style="
                                width: 40px;
                                height: 40px;
                                border-radius: 50%;
                                background: linear-gradient(135deg, #10b981, #059669);
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                margin: 0 auto;
                                color: white;
                            ">
                                <i class="fas fa-brain"></i>
                            </div>
                            <div class="modern-text-xs modern-text-gray-600">Sentiment</div>
                        </div>
                        <div class="modern-ai-feature modern-text-center">
                            <div class="modern-ai-icon modern-mb-2" style="
                                width: 40px;
                                height: 40px;
                                border-radius: 50%;
                                background: linear-gradient(135deg, #f59e0b, #d97706);
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                margin: 0 auto;
                                color: white;
                            ">
                                <i class="fas fa-shield-alt"></i>
                            </div>
                            <div class="modern-text-xs modern-text-gray-600">Spam Check</div>
                        </div>
                    </div>
                </div>

                <!-- Submit Button -->
                <div class="modern-submit-section modern-text-center">
                    <button type="submit" 
                            class="modern-button modern-button-primary modern-button-lg" 
                            id="submitFeedbackBtn"
                            style="
                                padding: var(--space-4) var(--space-8);
                                font-size: 1.125rem;
                                min-width: 200px;
                            ">
                        <i class="fas fa-paper-plane modern-mr-2"></i>
                        Submit Feedback
                    </button>
                </div>
            </div>
        `;

        this.initializeComponents();
    }

    initializeComponents() {
        // Initialize rating component
        this.createRatingComponent();
        
        // Initialize business search
        this.createBusinessSearch();
        
        // Setup character counter
        this.setupCharacterCounter();
    }

    createRatingComponent() {
        const ratingContainer = document.getElementById('ratingStars');
        if (!ratingContainer) return;

        ratingContainer.innerHTML = '';
        
        for (let i = 1; i <= 5; i++) {
            const star = document.createElement('span');
            star.className = 'modern-star';
            star.style.cssText = `
                font-size: 2rem;
                color: #d1d5db;
                cursor: pointer;
                transition: all 0.2s ease;
                margin: 0 4px;
            `;
            star.innerHTML = '<i class="fas fa-star"></i>';
            star.dataset.rating = i;

            star.addEventListener('click', () => this.setRating(i));
            star.addEventListener('mouseenter', () => this.highlightStars(i));
            
            ratingContainer.appendChild(star);
        }

        ratingContainer.addEventListener('mouseleave', () => this.highlightStars(this.rating));
    }

    createBusinessSearch() {
        const searchContainer = document.getElementById('businessSearchComponent');
        if (!searchContainer) return;

        searchContainer.innerHTML = `
            <div class="modern-search-input-container" style="position: relative;">
                <input type="text" 
                       class="modern-input" 
                       id="businessSearchInput"
                       placeholder="Search for a business..."
                       style="padding-left: 3rem;">
                <div style="
                    position: absolute;
                    left: 1rem;
                    top: 50%;
                    transform: translateY(-50%);
                    color: var(--gray-400);
                ">
                    <i class="fas fa-search"></i>
                </div>
                <div class="modern-search-dropdown" id="businessDropdown" style="
                    position: absolute;
                    top: 100%;
                    left: 0;
                    right: 0;
                    background: white;
                    border: 1px solid var(--gray-300);
                    border-radius: var(--radius-lg);
                    box-shadow: var(--shadow-lg);
                    max-height: 300px;
                    overflow-y: auto;
                    z-index: 1000;
                    display: none;
                    margin-top: 4px;
                "></div>
            </div>
        `;

        const searchInput = document.getElementById('businessSearchInput');
        const dropdown = document.getElementById('businessDropdown');

        let searchTimeout;
        searchInput.addEventListener('input', (e) => {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                this.searchBusinesses(e.target.value, dropdown);
            }, 300);
        });

        searchInput.addEventListener('focus', () => {
            if (this.businesses && this.businesses.length > 0) {
                this.showBusinessDropdown(dropdown, this.businesses.slice(0, 5));
            }
        });

        document.addEventListener('click', (e) => {
            if (!searchContainer.contains(e.target)) {
                dropdown.style.display = 'none';
            }
        });
    }

    setupCharacterCounter() {
        const commentInput = document.getElementById('comment');
        const charCount = document.getElementById('charCount');
        const charCounter = document.getElementById('charCounter');

        if (!commentInput || !charCount || !charCounter) return;

        commentInput.addEventListener('input', () => {
            const length = commentInput.value.length;
            charCount.textContent = length;
            
            // Update counter color based on length
            charCounter.className = 'modern-char-counter modern-text-sm';
            if (length > 450) {
                charCounter.classList.add('modern-text-red-600');
            } else if (length > 400) {
                charCounter.classList.add('modern-text-yellow-600');
            } else {
                charCounter.classList.add('modern-text-gray-500');
            }
        });
    }

    setRating(rating) {
        this.rating = rating;
        this.highlightStars(rating);
        
        const ratingValue = document.getElementById('ratingValue');
        const ratingDescription = document.getElementById('ratingDescription');
        
        if (ratingValue) ratingValue.textContent = rating;
        
        const descriptions = {
            1: 'Poor - Very dissatisfied',
            2: 'Fair - Somewhat dissatisfied', 
            3: 'Good - Satisfied',
            4: 'Very Good - Very satisfied',
            5: 'Excellent - Completely satisfied'
        };
        
        if (ratingDescription) ratingDescription.textContent = descriptions[rating] || 'Select a rating';
    }

    highlightStars(rating) {
        const stars = document.querySelectorAll('.modern-star');
        stars.forEach((star, index) => {
            if (index < rating) {
                star.style.color = '#fbbf24';
            } else {
                star.style.color = '#d1d5db';
            }
        });
    }

    async loadBusinesses() {
        try {
            const response = await fetch('/api/businesses/');
            this.businesses = await response.json();
        } catch (error) {
            console.error('Error loading businesses:', error);
            this.businesses = [];
        }
    }

    searchBusinesses(query, dropdown) {
        if (!query.trim()) {
            dropdown.style.display = 'none';
            return;
        }

        const filtered = this.businesses.filter(business => 
            business.name.toLowerCase().includes(query.toLowerCase()) ||
            business.location.toLowerCase().includes(query.toLowerCase()) ||
            business.description.toLowerCase().includes(query.toLowerCase())
        );

        this.showBusinessDropdown(dropdown, filtered.slice(0, 5));
    }

    showBusinessDropdown(dropdown, businesses) {
        dropdown.innerHTML = '';
        
        if (businesses.length === 0) {
            dropdown.innerHTML = '<div class="modern-p-4 modern-text-center modern-text-gray-500">No businesses found</div>';
        } else {
            businesses.forEach(business => {
                const item = document.createElement('div');
                item.className = 'modern-search-item';
                item.style.cssText = `
                    padding: var(--space-3) var(--space-4);
                    cursor: pointer;
                    border-bottom: 1px solid var(--gray-100);
                    transition: background-color 0.2s ease;
                `;
                item.innerHTML = `
                    <div class="modern-text-sm modern-font-semibold modern-text-gray-900">${business.name}</div>
                    <div class="modern-text-xs modern-text-gray-500">${business.location} • ${business.business_type}</div>
                `;

                item.addEventListener('mouseenter', () => {
                    item.style.backgroundColor = 'var(--gray-50)';
                });

                item.addEventListener('mouseleave', () => {
                    item.style.backgroundColor = 'transparent';
                });

                item.addEventListener('click', () => this.selectBusiness(business));

                dropdown.appendChild(item);
            });
        }

        dropdown.style.display = 'block';
    }

    selectBusiness(business) {
        this.selectedBusiness = business;
        
        // Update search input
        const searchInput = document.getElementById('businessSearchInput');
        if (searchInput) searchInput.value = business.name;
        
        // Hide dropdown
        const dropdown = document.getElementById('businessDropdown');
        if (dropdown) dropdown.style.display = 'none';
        
        // Show selected business display
        this.showSelectedBusiness(business);
    }

    showSelectedBusiness(business) {
        const display = document.getElementById('selectedBusinessDisplay');
        if (!display) return;

        display.style.display = 'block';
        display.innerHTML = `
            <div class="modern-selected-business-card modern-card" style="
                padding: var(--space-4);
                background: linear-gradient(135deg, var(--primary-50), var(--primary-100));
                border: 1px solid var(--primary-200);
                border-radius: var(--radius-lg);
            ">
                <div class="modern-flex modern-items-center modern-justify-between">
                    <div class="modern-flex modern-items-center modern-gap-3">
                        <div class="modern-business-avatar" style="
                            width: 40px;
                            height: 40px;
                            border-radius: var(--radius-lg);
                            background: linear-gradient(135deg, var(--primary-500), var(--primary-600));
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            color: white;
                        ">
                            <i class="fas fa-building"></i>
                        </div>
                        <div>
                            <div class="modern-text-sm modern-font-semibold modern-text-gray-900">${business.name}</div>
                            <div class="modern-text-xs modern-text-gray-600">${business.location}</div>
                        </div>
                    </div>
                    <button type="button" 
                            class="modern-button modern-button-secondary" 
                            onclick="this.closest('.modern-selected-business').style.display='none'; document.getElementById('businessSearchInput').value='';"
                            style="padding: var(--space-1) var(--space-2);">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
            </div>
        `;
    }

    setupEventListeners() {
        // Form submission
        const form = document.getElementById('feedbackForm');
        if (form) {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                this.submitFeedback();
            });
        }
    }

    async submitFeedback() {
        if (!this.validateForm()) {
            return;
        }

        const submitBtn = document.getElementById('submitFeedbackBtn');
        const originalText = submitBtn.innerHTML;
        
        // Show loading state
        submitBtn.innerHTML = '<span class="modern-spinner modern-mr-2"></span>Processing...';
        submitBtn.disabled = true;

        try {
            const data = {
                business: this.selectedBusiness.id,
                rating: this.rating,
                comment: document.getElementById('comment').value
            };

            const response = await fetch('/api/submit-feedback/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCookie('csrftoken')
                },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.showSuccessModal();
                this.resetForm();
            } else {
                this.showError(result.message || 'Failed to submit feedback');
            }
        } catch (error) {
            console.error('Error submitting feedback:', error);
            this.showError('An error occurred while submitting feedback');
        } finally {
            // Reset button state
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        }
    }

    validateForm() {
        let isValid = true;
        
        // Validate business selection
        if (!this.selectedBusiness) {
            this.showError('Please select a business');
            isValid = false;
        }
        
        // Validate rating
        if (this.rating === 0) {
            this.showError('Please select a rating');
            isValid = false;
        }
        
        // Validate comment
        const comment = document.getElementById('comment').value.trim();
        if (!comment) {
            this.showError('Please provide your feedback');
            isValid = false;
        }
        
        return isValid;
    }

    showSuccessModal() {
        if (window.ModernUI) {
            window.ModernUI.showModal({
                title: 'Feedback Submitted Successfully!',
                content: `
                    <div class="modern-text-center">
                        <div class="modern-success-icon modern-mb-4" style="
                            width: 80px;
                            height: 80px;
                            border-radius: 50%;
                            background: linear-gradient(135deg, #10b981, #059669);
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            margin: 0 auto;
                            color: white;
                            font-size: 2rem;
                        ">
                            <i class="fas fa-check"></i>
                        </div>
                        <p class="modern-text-gray-600">
                            Thank you for sharing your experience. Your feedback has been processed and will help the business improve.
                        </p>
                    </div>
                `,
                actions: [
                    {
                        text: 'Submit Another',
                        variant: 'modern-button-primary',
                        onClick: 'window.location.reload()'
                    },
                    {
                        text: 'Close',
                        variant: 'modern-button-secondary',
                        onClick: 'this.closest(".modern-modal").remove()'
                    }
                ]
            });
        }
    }

    showError(message) {
        if (window.ModernUI) {
            window.ModernUI.showToast(message, 'error');
        }
    }

    resetForm() {
        this.selectedBusiness = null;
        this.rating = 0;
        
        document.getElementById('businessSearchInput').value = '';
        document.getElementById('comment').value = '';
        document.getElementById('selectedBusinessDisplay').style.display = 'none';
        
        this.highlightStars(0);
        document.getElementById('ratingValue').textContent = '0';
        document.getElementById('ratingDescription').textContent = 'Select a rating';
        document.getElementById('charCount').textContent = '0';
    }

    getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    // Only initialize if we're on the feedback form page
    if (document.getElementById('feedbackForm')) {
        window.ModernFeedbackForm = new ModernFeedbackForm();
    }
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = ModernFeedbackForm;
}
