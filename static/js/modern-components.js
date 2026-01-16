// Modern React-like Components for BusinessFeedback
// Advanced UI components with modern design patterns

class ModernComponents {
    constructor() {
        this.components = new Map();
        this.init();
    }

    init() {
        this.createBusinessCard();
        this.createFeedbackCard();
        this.createRatingComponent();
        this.createSearchComponent();
        this.createStatsCard();
        this.createNavigationComponent();
        this.createFormComponents();
    }

    // Modern Business Card Component
    createBusinessCard() {
        this.components.set('BusinessCard', (options = {}) => {
            const {
                id,
                name,
                description,
                location,
                businessType,
                rating,
                reviewCount,
                logo,
                bayesianScore,
                rank,
                onClick
            } = options;

            const card = document.createElement('div');
            card.className = 'modern-business-card modern-card modern-animate-scale-in';
            card.style.cssText = `
                position: relative;
                overflow: hidden;
                cursor: pointer;
                transition: all 0.3s ease;
            `;

            const rankBadge = rank <= 3 ? `
                <div class="modern-rank-badge modern-rank-${rank}" style="
                    position: absolute;
                    top: 12px;
                    right: 12px;
                    width: 32px;
                    height: 32px;
                    border-radius: 50%;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-weight: 700;
                    font-size: 0.875rem;
                    color: white;
                    z-index: 2;
                    ${rank === 1 ? 'background: linear-gradient(135deg, #ffd700, #ffed4e); color: #000;' : ''}
                    ${rank === 2 ? 'background: linear-gradient(135deg, #c0c0c0, #e5e7eb); color: #000;' : ''}
                    ${rank === 3 ? 'background: linear-gradient(135deg, #cd7f32, #f59e0b); color: white;' : ''}
                    ${rank > 3 ? 'background: linear-gradient(135deg, var(--primary-600), var(--primary-700)); color: white;' : ''}
                ">
                    ${rank}
                </div>
            ` : '';

            card.innerHTML = `
                ${rankBadge}
                <div class="modern-p-6">
                    <div class="modern-flex modern-items-center modern-gap-4 modern-mb-4">
                        <div class="modern-business-logo" style="
                            width: 60px;
                            height: 60px;
                            border-radius: var(--radius-lg);
                            background: ${logo ? `url('${logo}')` : 'linear-gradient(135deg, var(--primary-500), var(--primary-600))'};
                            background-size: cover;
                            background-position: center;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            color: white;
                            font-size: 1.5rem;
                            box-shadow: var(--shadow-md);
                        ">
                            ${!logo ? '<i class="fas fa-building"></i>' : ''}
                        </div>
                        <div class="modern-flex-1">
                            <h3 class="modern-text-xl modern-font-bold modern-text-gray-900 modern-mb-1">${name}</h3>
                            <div class="modern-flex modern-items-center modern-gap-2 modern-mb-2">
                                <span class="modern-badge modern-badge-info">${businessType}</span>
                                <span class="modern-text-gray-500" style="font-size: 0.875rem;">
                                    <i class="fas fa-map-marker-alt"></i> ${location}
                                </span>
                            </div>
                        </div>
                    </div>
                    
                    <p class="modern-text-gray-600 modern-mb-4" style="line-height: 1.6;">${description}</p>
                    
                    <div class="modern-flex modern-justify-between modern-items-center">
                        <div class="modern-rating-component" data-rating="${rating}"></div>
                        <div class="modern-flex modern-items-center modern-gap-4">
                            <div class="modern-text-center">
                                <div class="modern-text-lg modern-font-bold modern-text-gray-900">${rating.toFixed(1)}</div>
                                <div class="modern-text-sm modern-text-gray-500">Rating</div>
                            </div>
                            <div class="modern-text-center">
                                <div class="modern-text-lg modern-font-bold modern-text-gray-900">${reviewCount}</div>
                                <div class="modern-text-sm modern-text-gray-500">Reviews</div>
                            </div>
                            <div class="modern-text-center">
                                <div class="modern-text-lg modern-font-bold modern-text-primary-600">${bayesianScore.toFixed(1)}</div>
                                <div class="modern-text-sm modern-text-gray-500">Score</div>
                            </div>
                        </div>
                    </div>
                </div>
            `;

            if (onClick) {
                card.addEventListener('click', () => onClick(id));
            }

            // Add hover effects
            card.addEventListener('mouseenter', () => {
                card.style.transform = 'translateY(-4px)';
                card.style.boxShadow = 'var(--shadow-2xl)';
            });

            card.addEventListener('mouseleave', () => {
                card.style.transform = 'translateY(0)';
                card.style.boxShadow = 'var(--shadow-lg)';
            });

            return card;
        });
    }

    // Modern Feedback Card Component
    createFeedbackCard() {
        this.components.set('FeedbackCard', (options = {}) => {
            const {
                id,
                user,
                business,
                rating,
                comment,
                sentiment,
                translatedComment,
                createdAt,
                isOffensive,
                onClick
            } = options;

            const card = document.createElement('div');
            card.className = 'modern-feedback-card modern-card modern-animate-fade-in-up';
            card.style.cssText = `
                border-left: 4px solid ${sentiment === 'POS' ? '#10b981' : sentiment === 'NEG' ? '#ef4444' : '#f59e0b'};
            `;

            const sentimentBadge = {
                'POS': { class: 'modern-badge-success', text: 'Positive', icon: 'fa-smile' },
                'NEG': { class: 'modern-badge-danger', text: 'Negative', icon: 'fa-frown' },
                'NEU': { class: 'modern-badge-warning', text: 'Neutral', icon: 'fa-meh' }
            }[sentiment] || { class: 'modern-badge-info', text: 'Unknown', icon: 'fa-question' };

            card.innerHTML = `
                <div class="modern-p-6">
                    <div class="modern-flex modern-justify-between modern-items-start modern-mb-4">
                        <div class="modern-flex modern-items-center modern-gap-3">
                            <div class="modern-user-avatar" style="
                                width: 40px;
                                height: 40px;
                                border-radius: 50%;
                                background: linear-gradient(135deg, var(--primary-500), var(--primary-600));
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                color: white;
                                font-weight: 600;
                            ">
                                ${user.username ? user.username.charAt(0).toUpperCase() : 'U'}
                            </div>
                            <div>
                                <div class="modern-text-sm modern-font-semibold modern-text-gray-900">${user.username || 'Anonymous'}</div>
                                <div class="modern-text-xs modern-text-gray-500">${new Date(createdAt).toLocaleDateString()}</div>
                            </div>
                        </div>
                        <div class="modern-flex modern-items-center modern-gap-2">
                            <span class="modern-badge ${sentimentBadge.class}">
                                <i class="fas ${sentimentBadge.icon}"></i> ${sentimentBadge.text}
                            </span>
                            ${isOffensive ? '<span class="modern-badge modern-badge-danger"><i class="fas fa-exclamation-triangle"></i> Flagged</span>' : ''}
                        </div>
                    </div>
                    
                    <div class="modern-rating-component modern-mb-4" data-rating="${rating}"></div>
                    
                    <div class="modern-feedback-content">
                        <p class="modern-text-gray-700 modern-mb-3" style="line-height: 1.6;">"${comment}"</p>
                        ${translatedComment && translatedComment !== comment ? `
                            <div class="modern-translated-content" style="
                                background: var(--gray-50);
                                padding: var(--space-3);
                                border-radius: var(--radius-md);
                                border-left: 3px solid var(--primary-500);
                            ">
                                <div class="modern-text-xs modern-text-gray-500 modern-mb-1">
                                    <i class="fas fa-language"></i> Translated
                                </div>
                                <p class="modern-text-sm modern-text-gray-600">"${translatedComment}"</p>
                            </div>
                        ` : ''}
                    </div>
                    
                    <div class="modern-flex modern-justify-between modern-items-center modern-mt-4">
                        <span class="modern-text-xs modern-text-gray-500">
                            <i class="fas fa-building"></i> ${business.name}
                        </span>
                        <div class="modern-flex modern-gap-2">
                            <button class="modern-button modern-button-secondary" style="padding: var(--space-1) var(--space-2); font-size: 0.75rem;">
                                <i class="fas fa-thumbs-up"></i>
                            </button>
                            <button class="modern-button modern-button-secondary" style="padding: var(--space-1) var(--space-2); font-size: 0.75rem;">
                                <i class="fas fa-share"></i>
                            </button>
                        </div>
                    </div>
                </div>
            `;

            if (onClick) {
                card.addEventListener('click', () => onClick(id));
            }

            return card;
        });
    }

    // Modern Rating Component
    createRatingComponent() {
        this.components.set('RatingComponent', (options = {}) => {
            const {
                rating = 0,
                maxRating = 5,
                size = 'medium',
                interactive = false,
                onChange
            } = options;

            const container = document.createElement('div');
            container.className = 'modern-rating-component';
            container.style.cssText = `
                display: inline-flex;
                align-items: center;
                gap: 2px;
            `;

            const sizeClasses = {
                small: '12px',
                medium: '16px',
                large: '20px',
                xlarge: '24px'
            };

            for (let i = 1; i <= maxRating; i++) {
                const star = document.createElement('span');
                star.className = 'modern-star';
                star.style.cssText = `
                    font-size: ${sizeClasses[size]};
                    color: ${i <= rating ? '#fbbf24' : '#d1d5db'};
                    cursor: ${interactive ? 'pointer' : 'default'};
                    transition: all 0.2s ease;
                `;
                star.innerHTML = '<i class="fas fa-star"></i>';

                if (interactive) {
                    star.addEventListener('mouseenter', () => {
                        for (let j = 1; j <= maxRating; j++) {
                            const starEl = container.children[j - 1];
                            starEl.style.color = j <= i ? '#fbbf24' : '#d1d5db';
                        }
                    });

                    star.addEventListener('click', () => {
                        if (onChange) onChange(i);
                    });
                }

                container.appendChild(star);
            }

            if (interactive) {
                container.addEventListener('mouseleave', () => {
                    for (let i = 1; i <= maxRating; i++) {
                        const star = container.children[i - 1];
                        star.style.color = i <= rating ? '#fbbf24' : '#d1d5db';
                    }
                });
            }

            return container;
        });
    }

    // Modern Search Component
    createSearchComponent() {
        this.components.set('SearchComponent', (options = {}) => {
            const {
                placeholder = 'Search...',
                onSearch,
                onSelect,
                suggestions = [],
                className = ''
            } = options;

            const container = document.createElement('div');
            container.className = `modern-search-component ${className}`;
            container.style.cssText = `
                position: relative;
                width: 100%;
            `;

            const input = document.createElement('input');
            input.type = 'text';
            input.className = 'modern-input';
            input.placeholder = placeholder;
            input.style.cssText = `
                padding-left: 3rem;
                background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' fill='none' viewBox='0 0 24 24' stroke='%236b7280'%3E%3Cpath stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z'/%3E%3C/svg%3E");
                background-repeat: no-repeat;
                background-position: 1rem center;
                background-size: 1rem;
            `;

            const dropdown = document.createElement('div');
            dropdown.className = 'modern-search-dropdown';
            dropdown.style.cssText = `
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
            `;

            container.appendChild(input);
            container.appendChild(dropdown);

            let searchTimeout;
            input.addEventListener('input', (e) => {
                clearTimeout(searchTimeout);
                searchTimeout = setTimeout(() => {
                    if (onSearch) {
                        onSearch(e.target.value, (results) => {
                            this.updateSearchDropdown(dropdown, results, onSelect);
                        });
                    }
                }, 300);
            });

            input.addEventListener('focus', () => {
                if (suggestions.length > 0) {
                    this.updateSearchDropdown(dropdown, suggestions, onSelect);
                }
            });

            document.addEventListener('click', (e) => {
                if (!container.contains(e.target)) {
                    dropdown.style.display = 'none';
                }
            });

            return container;
        });
    }

    updateSearchDropdown(dropdown, results, onSelect) {
        dropdown.innerHTML = '';
        
        if (results.length === 0) {
            dropdown.innerHTML = '<div class="modern-p-4 modern-text-center modern-text-gray-500">No results found</div>';
        } else {
            results.forEach(result => {
                const item = document.createElement('div');
                item.className = 'modern-search-item';
                item.style.cssText = `
                    padding: var(--space-3) var(--space-4);
                    cursor: pointer;
                    border-bottom: 1px solid var(--gray-100);
                    transition: background-color 0.2s ease;
                `;
                item.innerHTML = `
                    <div class="modern-text-sm modern-font-semibold modern-text-gray-900">${result.title || result.name}</div>
                    ${result.subtitle ? `<div class="modern-text-xs modern-text-gray-500">${result.subtitle}</div>` : ''}
                `;

                item.addEventListener('mouseenter', () => {
                    item.style.backgroundColor = 'var(--gray-50)';
                });

                item.addEventListener('mouseleave', () => {
                    item.style.backgroundColor = 'transparent';
                });

                item.addEventListener('click', () => {
                    if (onSelect) onSelect(result);
                    dropdown.style.display = 'none';
                });

                dropdown.appendChild(item);
            });
        }

        dropdown.style.display = 'block';
    }

    // Modern Stats Card Component
    createStatsCard() {
        this.components.set('StatsCard', (options = {}) => {
            const {
                title,
                value,
                change,
                changeType = 'neutral',
                icon,
                color = 'primary',
                onClick
            } = options;

            const card = document.createElement('div');
            card.className = 'modern-stats-card modern-card modern-animate-scale-in';
            card.style.cssText = `
                cursor: ${onClick ? 'pointer' : 'default'};
                background: linear-gradient(135deg, var(--${color}-50), var(--${color}-100));
                border: 1px solid var(--${color}-200);
            `;

            const changeColors = {
                positive: '#10b981',
                negative: '#ef4444',
                neutral: '#6b7280'
            };

            const changeIcons = {
                positive: 'fa-arrow-up',
                negative: 'fa-arrow-down',
                neutral: 'fa-minus'
            };

            card.innerHTML = `
                <div class="modern-p-6">
                    <div class="modern-flex modern-justify-between modern-items-start modern-mb-4">
                        <div class="modern-stats-icon" style="
                            width: 48px;
                            height: 48px;
                            border-radius: var(--radius-lg);
                            background: linear-gradient(135deg, var(--${color}-500), var(--${color}-600));
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            color: white;
                            font-size: 1.25rem;
                        ">
                            <i class="${icon}"></i>
                        </div>
                        ${change ? `
                            <div class="modern-flex modern-items-center modern-gap-1" style="
                                color: ${changeColors[changeType]};
                                font-size: 0.875rem;
                                font-weight: 600;
                            ">
                                <i class="fas ${changeIcons[changeType]}"></i>
                                <span>${change}</span>
                            </div>
                        ` : ''}
                    </div>
                    
                    <div class="modern-stats-content">
                        <div class="modern-text-3xl modern-font-bold modern-text-gray-900 modern-mb-1">${value}</div>
                        <div class="modern-text-sm modern-text-gray-600">${title}</div>
                    </div>
                </div>
            `;

            if (onClick) {
                card.addEventListener('click', onClick);
            }

            return card;
        });
    }

    // Modern Navigation Component
    createNavigationComponent() {
        this.components.set('NavigationComponent', (options = {}) => {
            const {
                brand = 'BusinessFeedback',
                brandIcon = 'fas fa-comments',
                items = [],
                user = null,
                onUserAction
            } = options;

            const nav = document.createElement('nav');
            nav.className = 'modern-nav';
            nav.style.cssText = `
                background: white;
                border-bottom: 1px solid var(--gray-200);
                box-shadow: var(--shadow-sm);
                position: sticky;
                top: 0;
                z-index: 100;
            `;

            nav.innerHTML = `
                <div class="modern-container">
                    <div class="modern-flex modern-items-center modern-justify-between" style="height: 64px;">
                        <div class="modern-flex modern-items-center modern-gap-4">
                            <a href="/" class="modern-flex modern-items-center modern-gap-2" style="text-decoration: none;">
                                <div style="
                                    width: 32px;
                                    height: 32px;
                                    border-radius: var(--radius-md);
                                    background: linear-gradient(135deg, var(--primary-500), var(--primary-600));
                                    display: flex;
                                    align-items: center;
                                    justify-content: center;
                                    color: white;
                                ">
                                    <i class="${brandIcon}"></i>
                                </div>
                                <span class="modern-text-xl modern-font-bold modern-text-gray-900">${brand}</span>
                            </a>
                            
                            <div class="modern-nav-items modern-flex modern-gap-1">
                                ${items.map(item => `
                                    <a href="${item.href}" class="modern-nav-item modern-button modern-button-secondary" style="
                                        padding: var(--space-2) var(--space-4);
                                        text-decoration: none;
                                        border-radius: var(--radius-md);
                                        transition: all 0.2s ease;
                                    ">
                                        ${item.icon ? `<i class="${item.icon}"></i>` : ''}
                                        ${item.text}
                                    </a>
                                `).join('')}
                            </div>
                        </div>
                        
                        <div class="modern-flex modern-items-center modern-gap-3">
                            ${user ? `
                                <div class="modern-user-menu modern-flex modern-items-center modern-gap-2">
                                    <div class="modern-user-avatar" style="
                                        width: 32px;
                                        height: 32px;
                                        border-radius: 50%;
                                        background: linear-gradient(135deg, var(--primary-500), var(--primary-600));
                                        display: flex;
                                        align-items: center;
                                        justify-content: center;
                                        color: white;
                                        font-weight: 600;
                                        font-size: 0.875rem;
                                    ">
                                        ${user.username ? user.username.charAt(0).toUpperCase() : 'U'}
                                    </div>
                                    <span class="modern-text-sm modern-font-semibold modern-text-gray-900">${user.username}</span>
                                    <button class="modern-button modern-button-secondary" style="padding: var(--space-1);">
                                        <i class="fas fa-chevron-down"></i>
                                    </button>
                                </div>
                            ` : `
                                <div class="modern-auth-buttons modern-flex modern-gap-2">
                                    <a href="/auth/login/" class="modern-button modern-button-secondary">Login</a>
                                    <a href="/auth/register/" class="modern-button modern-button-primary">Register</a>
                                </div>
                            `}
                        </div>
                    </div>
                </div>
            `;

            return nav;
        });
    }

    // Modern Form Components
    createFormComponents() {
        // Enhanced Form Field
        this.components.set('FormField', (options = {}) => {
            const {
                label,
                type = 'text',
                placeholder = '',
                value = '',
                required = false,
                error = '',
                help = '',
                icon = '',
                className = ''
            } = options;

            const field = document.createElement('div');
            field.className = `modern-form-field ${className}`;
            field.style.cssText = `
                margin-bottom: var(--space-6);
            `;

            field.innerHTML = `
                <label class="modern-form-label modern-text-sm modern-font-semibold modern-text-gray-700 modern-mb-2" style="display: block;">
                    ${icon ? `<i class="${icon} modern-mr-2"></i>` : ''}
                    ${label}
                    ${required ? '<span style="color: #ef4444;">*</span>' : ''}
                </label>
                
                <div class="modern-form-input-wrapper" style="position: relative;">
                    <input type="${type}" 
                           class="modern-input ${error ? 'modern-input-error' : ''}" 
                           placeholder="${placeholder}" 
                           value="${value}"
                           ${required ? 'required' : ''}
                           style="
                               ${icon ? 'padding-left: 3rem;' : ''}
                               ${error ? 'border-color: #ef4444;' : ''}
                           ">
                    ${icon ? `
                        <div style="
                            position: absolute;
                            left: 1rem;
                            top: 50%;
                            transform: translateY(-50%);
                            color: var(--gray-400);
                        ">
                            <i class="${icon}"></i>
                        </div>
                    ` : ''}
                </div>
                
                ${error ? `
                    <div class="modern-form-error modern-text-sm modern-text-red-600 modern-mt-1">
                        <i class="fas fa-exclamation-circle"></i> ${error}
                    </div>
                ` : ''}
                
                ${help ? `
                    <div class="modern-form-help modern-text-xs modern-text-gray-500 modern-mt-1">
                        ${help}
                    </div>
                ` : ''}
            `;

            return field;
        });

        // Enhanced Textarea
        this.components.set('TextareaField', (options = {}) => {
            const {
                label,
                placeholder = '',
                value = '',
                rows = 4,
                required = false,
                error = '',
                help = '',
                maxLength = null,
                className = ''
            } = options;

            const field = document.createElement('div');
            field.className = `modern-form-field ${className}`;
            field.style.cssText = `
                margin-bottom: var(--space-6);
            `;

            field.innerHTML = `
                <label class="modern-form-label modern-text-sm modern-font-semibold modern-text-gray-700 modern-mb-2" style="display: block;">
                    ${label}
                    ${required ? '<span style="color: #ef4444;">*</span>' : ''}
                </label>
                
                <textarea class="modern-input ${error ? 'modern-input-error' : ''}" 
                          placeholder="${placeholder}" 
                          rows="${rows}"
                          ${required ? 'required' : ''}
                          ${maxLength ? `maxlength="${maxLength}"` : ''}
                          style="
                              resize: vertical;
                              min-height: ${rows * 1.5}rem;
                              ${error ? 'border-color: #ef4444;' : ''}
                          ">${value}</textarea>
                
                ${maxLength ? `
                    <div class="modern-char-counter modern-text-xs modern-text-gray-500 modern-mt-1 modern-text-right">
                        <span class="modern-current-length">0</span>/${maxLength} characters
                    </div>
                ` : ''}
                
                ${error ? `
                    <div class="modern-form-error modern-text-sm modern-text-red-600 modern-mt-1">
                        <i class="fas fa-exclamation-circle"></i> ${error}
                    </div>
                ` : ''}
                
                ${help ? `
                    <div class="modern-form-help modern-text-xs modern-text-gray-500 modern-mt-1">
                        ${help}
                    </div>
                ` : ''}
            `;

            // Add character counter if maxLength is set
            if (maxLength) {
                const textarea = field.querySelector('textarea');
                const counter = field.querySelector('.modern-current-length');
                
                textarea.addEventListener('input', () => {
                    counter.textContent = textarea.value.length;
                });
            }

            return field;
        });
    }

    // Get component by name
    get(name) {
        return this.components.get(name);
    }

    // Create component instance
    create(name, options) {
        const component = this.components.get(name);
        if (component) {
            return component(options);
        }
        throw new Error(`Component "${name}" not found`);
    }
}

// Initialize Modern Components when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.ModernComponents = new ModernComponents();
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = ModernComponents;
}
