## Machine Learning Pipeline

The system processes incoming feedback through a simple ML pipeline that normalizes language and runs analysis before summarization:

```mermaid
flowchart LR
    A[User Feedback] --> B{Language\nDetected?}
    B -- Nepali/Other --> C[Translate to English]
    B -- English --> D
    C --> D[Profanity Detection]
    D --> E[Sentiment Analysis]
    E --> F[Summarization]
    F --> G[Store & Display\n(Dashboard, Profiles)]
```

- Translation: Non-English (e.g., Nepali) feedback is converted to English.
- Profanity detection: Flags/filters offensive content.
- Sentiment analysis: Classifies as Positive/Negative/Neutral.
- Summarization: Generates concise summaries for dashboards.

# BusinessFeedback - Intelligent Business Feedback Management System

A comprehensive Django-based platform that enables businesses to collect, analyze, and manage customer feedback with AI-powered insights and advanced ranking algorithms.

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 12+
- Virtual Environment

### Setup
1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Create `.env` file with required environment variables
5. Create logs directory: `mkdir -p logs`

### Database Setup & Run Server
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Start development server
python manage.py runserver
```

###Keys
```bash

DATABASE_URL='neon db postgre string connection'
GROQ_API_KEY='grok api key'
```

Visit `http://localhost:8000` to access the application.

## 🛠️ Technology Stack

### Backend Technologies
- **Django 4.2+** - Web framework
- **Django REST Framework** - API development
- **PostgreSQL** - Primary database
- **Python 3.11+** - Programming language

#### Database Hosting (Neon for PostgreSQL)
- The project uses a Neon serverless PostgreSQL instance via `DATABASE_URL`.
- Benefits: autoscaling, pooled connections, and managed storage—ideal for bursty web workloads and development agility.

### Frontend Technologies
- **HTML5 & CSS3** - Structure and styling
- **JavaScript (ES6+)** - Interactive functionality
- **Bootstrap 5** - Responsive UI framework
- **Chart.js** - Data visualization
- **AOS (Animate On Scroll)** - Scroll animations
- **Font Awesome** - Icons

### AI & Machine Learning
- **Groq LLM API** - AI-powered sentiment analysis and feedback usefulness classification
- **Custom NLP Models** - Profanity detection and content analysis
- **Translation Services** - Nepali to English translation
- **Feedback Usefulness Analysis** - Context-aware relevance detection

#### LLM Models Used and Rationale
- **Llama 3.3 70B (via Groq)**: Primary model for accurate, fast classification (sentiment, usefulness) and concise summaries; great reasoning with low latency.
- **Mistral/Mixtral family (via Groq, fallback)**: Lightweight alternative for utility tasks when ultra-low latency is preferred.

#### Why Groq API
- **Low latency** for interactive UX
- **Cost efficiency** for sustained workloads
- **Operational simplicity** with stable SDKs and reliable uptime

### Development Tools
- **Git** - Version control
- **Virtual Environment** - Dependency isolation
- **Django Debug Toolbar** - Development debugging
- **Pillow** - Image processing
- **Requests** - HTTP library

### Security & Performance
- **Content Security Policy (CSP)** - Security headers
- **CORS** - Cross-origin resource sharing
- **SQL Injection Protection** - Django ORM
- **XSS Protection** - Template auto-escaping
- **CSRF Protection** - Django middleware

## 🏗️ System Architecture

### Database Schema (ER Diagram)

```mermaid
erDiagram
    AuthUser ||--|| UserProfile : has
    AuthUser ||--o{ Businesses : owns
    Users ||--o{ Feedbacks : creates
    Businesses ||--o{ Feedbacks : receives

    AuthUser {
        int id PK
        string username
        string email
        string first_name
        string last_name
        boolean is_active
        datetime date_joined
    }

    UserProfile {
        int id PK
        int user_id FK
        string phone_number
        string profession
        text address
        text bio
        date date_of_birth
        image profile_picture
        boolean email_notifications
        boolean sms_notifications
    }

    Users {
        int id PK
        string username
        string email
        string profession
        string address
        string phone_number
        datetime date_joined
        boolean is_active
        boolean is_verified
        image profile_picture
        text bio
    }

    Businesses {
        int id PK
        string name
        text description
        string location
        string contact_email
        string contact_phone
        string website
        image logo
        date established_date
        boolean is_active
        decimal rating
        int reviews_count
        string business_type
        int owner_id FK
        text ai_summary
        datetime summary_updated_at
    }

    Feedbacks {
        int id PK
        int user_id FK
        int business_id FK
        text comment
        decimal rating
        datetime created_at
        string sentiment
        boolean is_spam
        boolean is_blocked
        boolean is_useful
    }
```

### Use Case Diagram

```mermaid
flowchart LR
    %% Actors
    actorVisitor[Visitor]
    actorUser[Registered User]
    actorOwner[Business Owner]
    actorAdmin[Administrator]
    extAI[[AI Services]]

    %% System boundary
    subgraph BusinessFeedback [System Boundary: BusinessFeedback]
        UC_Browse((Browse Businesses))
        UC_ViewBusiness((View Business Profile))
        UC_ViewFeedbacks((View Feedbacks))
        UC_Register((Register))
        UC_Login((Login))
        UC_SubmitFeedback((Submit Feedback))
        UC_UploadImage((Upload Images))
        UC_ViewRankings((View Rankings))
        UC_BizRank((Business Rankings))
        UC_UserRank((User Rankings))
        UC_CatRank((Category Rankings))
        UC_ManageProfile((Manage Profile))
        UC_ManageBusiness((Manage Business))
        UC_GenerateSummary((Generate AI Summary))
        UC_Dashboard((Analytics Dashboard))
        UC_Moderate((Moderate Feedback))
    end

    %% Actor associations
    actorVisitor --> UC_Browse
    actorVisitor --> UC_ViewBusiness
    actorVisitor --> UC_Register
    actorVisitor --> UC_Login

    actorUser --> UC_SubmitFeedback
    actorUser --> UC_ViewRankings
    actorUser --> UC_ManageProfile

    actorOwner --> UC_ManageBusiness
    actorOwner --> UC_GenerateSummary
    actorOwner --> UC_Dashboard
    actorOwner --> UC_ViewRankings

    actorAdmin --> UC_Moderate
    actorAdmin --> UC_ManageBusiness

    %% Includes and Extends
    UC_ViewBusiness -.->|<<include>>| UC_ViewFeedbacks
    UC_ViewRankings -.->|<<include>>| UC_BizRank
    UC_ViewRankings -.->|<<include>>| UC_UserRank
    UC_ViewRankings -.->|<<include>>| UC_CatRank
    UC_SubmitFeedback -.->|<<extend>>| UC_UploadImage

    %% External AI interactions
    UC_GenerateSummary -.-> extAI
    UC_SubmitFeedback -.->|Sentiment/Profanity/Usefulness| extAI

    %% Styles
    classDef actor fill:#ffffff,stroke:#333,stroke-width:1px;
    class actorVisitor,actorUser,actorOwner,actorAdmin actor;
```

### UML Class Diagram

```mermaid
classDiagram
    direction LR

    class AuthUser {
      +id: int
      +username: string
      +email: string
      +first_name: string
      +last_name: string
      +is_active: bool
      +date_joined: datetime
      +set_password(raw_password): void
      +check_password(raw_password): bool
    }

    class UserProfile {
      +id: int
      +phone_number: string
      +profession: string
      +address: text
      +bio: text
      +date_of_birth: date
      +profile_picture: image
      +email_notifications: bool
      +sms_notifications: bool
      +phone: string
      +get_profession(): string
      +__str__(): string
    }

    class Users {
      +id: int
      +username: string
      +email: string
      +profession: string
      +address: string
      +phone_number: string
      +date_joined: datetime
      +is_active: bool
      +is_verified: bool
      +profile_picture: image
      +bio: text
      +__str__(): string
    }

    class Businesses {
      +id: int
      +name: string
      +description: text
      +location: string
      +contact_email: email
      +contact_phone: string
      +website: url
      +logo: image
      +established_date: date
      +is_active: bool
      +rating: decimal
      +reviews_count: int
      +business_type: enum
      +ai_summary: text
      +summary_updated_at: datetime
      +__str__(): string
    }

    class Feedbacks {
      +id: int
      +user_id: int
      +business_id: int
      +comment: text
      +rating: decimal
      +created_at: datetime
      +sentiment: string
      +is_spam: bool
      +is_blocked: bool
      +is_useful: bool
      +save(args...): void
      +update_business_rating(): void
      +__str__(): string
    }

    %% Relationships with accurate multiplicities
    AuthUser "1" *-- "1" UserProfile : composition
    AuthUser "1" -- "0..*" Businesses : owner
    Users "1" -- "0..*" Feedbacks : author
    Businesses "1" -- "0..*" Feedbacks : target

    %% Notes (use simple 'note for' to maximize GitHub compatibility)
    note for Users "Legacy user table used by Feedbacks\\n(kept for backward compatibility)"
    note for AuthUser "Django built-in auth.User\\nused for authentication/ownership"
    note for Feedbacks "sentiment values: POS | NEG | NEU\\nrating: 0.0..5.0 step 0.1\\nnon-spam used for aggregates"
```

### Object Diagram (Snapshot)

```mermaid
flowchart LR
    subgraph Snapshot [Object Snapshot: Example State]
      au1["au1: AuthUser\nusername=owner01\nemail=owner01@bizz.com\nis_active=true"]
      up1["up1: UserProfile\nprofession=Owner\nphone=+1-555-0100\nemail_notifications=true"]
      b1["b1: Businesses\nname=Blue Cafe\nlocation=Kathmandu\nbusiness_type=FOOD\nrating=4.5\nreviews_count=12"]
      u1["u1: Users\nusername=jdoe\nemail=jdoe@bizz.com\nis_active=true\nis_verified=false"]
      f1["f1: Feedbacks\nrating=4.0\nsentiment=POS\nis_spam=false\nis_useful=true\ncreated_at=2025-11-03 10:24"]
      f2["f2: Feedbacks\nrating=0.0\nsentiment=\nis_spam=true\nis_useful=false\ncreated_at=2025-11-03 10:30"]
    end

    %% Links between instances (associations)
    au1 ---|1..1| up1
    au1 ---|1..*| b1
    u1 ---|1..*| f1
    b1 ---|1..*| f1
    u1 ---|1..*| f2
    b1 ---|1..*| f2

    %% Labels
    linkStyle default stroke:#666,stroke-width:1.2px
```

### Sequence Diagram - Submit Feedback

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant UI as Web UI
    participant FB as Feedbacks (Model)
    participant AI as AI Services
    participant BUS as Businesses (Model)

    U->>UI: Submit feedback form
    UI->>FB: save(comment, rating, business, user)
    activate FB
    FB->>AI: translate_text(comment)
    AI-->>FB: translated_comment
    FB->>AI: detect_offensive_content(translated_comment)
    AI-->>FB: result (offensive|clean)
    alt clean
        FB->>AI: classify_sentiment(translated_comment)
        AI-->>FB: sentiment (POS|NEG|NEU)
        FB->>AI: classify_usefulness(translated_comment, business_type, name)
        AI-->>FB: usefulness (useful|not_useful)
    else offensive
        FB-->>FB: set is_spam=true, sentiment=null, is_useful=false
    end
    opt translation failed
        FB-->>FB: keep original comment as fallback
    end
    opt AI service error
        FB-->>FB: defaults -> sentiment=NEU, is_useful=true
    end
    FB->>BUS: update_business_rating()
    deactivate FB
    BUS-->>UI: updated rating, reviews_count
    UI-->>U: Show success and updated business rating
```

### Activity Diagram - Feedback Workflow

```mermaid
flowchart TD
    start([Start])
    browse[Browse Businesses]
    view[View Business]
    login{Logged in?}
    auth[Register / Login]
    write[Write Feedback]
    submit[Submit Feedback]
    ai[AI Processing]
    spam{Spam?}
    publish[Publish Feedback]
    block[Block as Spam]
    update[Update Business Rating]
    done([End])

    start --> browse --> view --> login
    login -- Yes --> write --> submit --> ai --> spam
    ai --> needsTrans{Needs translation?}
    needsTrans -- Yes --> translate[Translate Text]
    needsTrans -- No --> profanity[Profanity Check]
    translate --> profanity[Profanity Check]
    profanity --> spam
    login -- No --> auth --> write
    spam -- No --> analyze[Sentiment & Usefulness] --> publish --> update --> done
    spam -- Yes --> block --> done
```

### State Diagram - Feedback Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted: save()
    Submitted --> Translated: translation ok
    Submitted --> Evaluated: translation skipped
    Translated --> Evaluated: profanity/sentiment/usefulness
    Evaluated --> Blocked: Profanity detected
    Evaluated --> Moderation: Valid content
    Moderation --> Published: Approved
    Moderation --> Blocked: Rejected
    Published --> [*]
    Blocked --> [*]
```

### Component Diagram

```mermaid
flowchart LR
    %% Layers
    subgraph Client [Client]
      UI["Browser UI\n(Templates + JS + CSS)"]
    end

    subgraph Backend [Django Backend]
      subgraph Apps [Django Apps]
        APP_User["User app\n(models, views, serializers)"]
        APP_Business["Business app\n(models, views, serializers)"]
        APP_Feedback["Feedback app\n(models, views, serializers)"]
        APP_AI["AI app\n(services: translate, sentiment, profanity, usefulness, summary)"]
      end
      AUTH["Django auth/session"]
      TEMPLATES["Django templates engine"]
      STATICF["Static files handler"]
      GUNICORN["Gunicorn WSGI server"]
    end

    subgraph DataLayer [Data Layer]
      PG[(PostgreSQL DB)]
      MEDIA[(Media storage - logos, profile_pics)]
      CACHE[(Cache/Redis)]
    end

    subgraph External [External Services]
      GROQ[[Groq LLM API]]
    end

    %% Interactions
    UI -->|HTTP| GUNICORN
    GUNICORN --> TEMPLATES
    GUNICORN --> STATICF
    GUNICORN --> AUTH
    GUNICORN --> APP_User
    GUNICORN --> APP_Business
    GUNICORN --> APP_Feedback
    GUNICORN --> APP_AI

    %% Persistence
    APP_User --> PG
    APP_Business --> PG
    APP_Feedback --> PG
    AUTH --> PG
    APP_Business --> MEDIA
    APP_User --> MEDIA

    %% Caching (optional)
    AUTH -. uses .-> CACHE
    APP_Business -. uses .-> CACHE

    %% AI service calls
    APP_AI -->|HTTP| GROQ
```

### Deployment Diagram (Target Dockerized Setup)

```mermaid
flowchart LR
    subgraph Host [Docker Host / VM]
      subgraph Net [Docker Network: bizz_net]
        NGINX["Container: nginx:alpine\nports: 80->8000"]
        WEB["Container: python:3.11-slim\nDjango + Gunicorn\nimage: app:latest"]
        DB["Container: postgres:16\nPOSTGRES_DB=businessfeedback"]
        REDIS["Container: redis:7 (optional)"]
      end
      VOL_MEDIA["Volume: media/"]
      VOL_STATIC["Volume: static/ (collected)"]
      VOL_DB["Volume: pgdata/"]
    end

    %% Mappings
    NGINX -->|proxy_pass :8000| WEB
    WEB -->|ORM| DB
    WEB -->|cache| REDIS
    WEB --- VOL_MEDIA
    WEB --- VOL_STATIC
    DB --- VOL_DB

    %% External service
    WEB -->|HTTPS| GROQ_API[[Groq API]]
```

## 📋 Forms and Report Design

### Key Forms
- Registration/Login:
  - Fields: username, email, password, confirm password
  - Validation: unique username/email, password length/match
  - Errors: inline per-field; toast for generic failures
- Add Business:
  - Fields: name, description, type, location, contact_email, contact_phone, website, logo
  - Validation: required name/type; email/URL format; image type/size
- Add Feedback:
  - Fields: rating (0–5, step 0.1), comment (max 5,000), images (optional)
  - Validation: rating range; comment required and profanity-checked (AI)
- Edit Profile:
  - Fields: phone_number, profession, address, bio, date_of_birth, profile_picture
  - Validation: image constraints; phone format (E.164); bio length

```mermaid
flowchart TD
    start([Open Form]) --> fill[Fill Inputs]
    fill --> submit[Submit]
    submit --> validate{Client + Server Validation}
    validate -- fail --> errors[Inline Error Messages]
    errors --> fill
    validate -- pass --> save[Persist via Django/DRF]
    save --> success[Toast + Redirect]
```

### Reports
- Business Analytics Report (per Business):
  - KPIs: avg_rating (non-spam), reviews_count, positivity, PCR score
  - Visuals: trend chart (ratings over time), sentiment distribution
  - AI Summary: latest `ai_summary` with `summary_updated_at`
- User Rankings Report:
  - Metrics: useful_count, total_feedbacks, recency_bonus, final_score
  - Listing: top-N users with drill-down to profile and feedbacks

## 🧩 Interface and Dialogue Design

### Navigation & Layout
- Global: top navbar, breadcrumb per detail page, responsive cards and tables
- Primary paths: Browse Businesses → Business Profile → Submit Feedback; Dashboard → Generate AI Summary

### Dialogues and Feedback
- Form feedback: inline per-field, non-blocking toasts for success/info/error
- Destructive actions: confirm modal with primary/secondary actions
- Long-running tasks (AI summary): non-blocking modal with spinner + cancel

```mermaid
flowchart LR
    open[Click Generate AI Summary] --> modal[Open Non-blocking Modal]
    modal --> req[Backend POST AI summary]
    req --> pending{Completed?}
    pending -- No --> spinner[Show Spinner]
    spinner --> pending
    pending -- Yes --> ok[Render Summary + Updated Timestamp]
    ok --> close[Close Modal]
```

### Accessibility & Standards
- Keyboard reachable controls; ARIA roles on modals, toasts
- Color contrast ≥ WCAG AA; focus outlines preserved
- Clear error text with field association

 

### Core Components

#### 1. **Authentication System**
- User registration and login
- Profile management
- Business owner verification
- Session management
- Password reset functionality

#### 2. **Business Management**
- Business registration and profiles
- Category-based organization
- Logo and image uploads
- Location-based services
- Business analytics dashboard

#### 3. **Feedback System**
- Multi-rating feedback collection
- Text-based reviews
- Image uploads
- Spam detection and filtering
- Real-time feedback processing

#### 4. **AI-Powered Analytics**
- Sentiment analysis (Positive/Negative/Neutral)
- Profanity detection and content filtering
- Language translation (Nepali ↔ English)
- Feedback usefulness classification (Context-aware relevance detection)
- AI-generated business summaries with weekly insights
- Real-time summary generation and updates
- Fallback summary system for rate limit handling
- Trend analysis and insights

#### 5. **Ranking Algorithms**

##### **Business Rankings - PCR (Positive-Confidence-Recency)**
```python
# Final score
# PCR = 0.5 * Positivity + 0.3 * QualityConfidence + 0.2 * Recency

# Positivity (volume-weighted positive rate)
positivity = (positive_nonspam_count / nonspam_count) * (log1p(nonspam_count) / log1p(max_nonspam_count))

# QualityConfidence (confidence-aware quality of reviews)
# good = count(rating >= 4, nonspam), n = nonspam_count
wilson = wilson_lower_bound(good / n, z=1.96)
quality_confidence = 0.7 * wilson + 0.3 * (avg_rating_nonspam / 5)

# Recency (freshness of latest non-spam review)
recency = exp(-lambda_decay * days_since_last_review)   # lambda_decay ≈ 0.03
```

**Why this is better than plain averages:**
- Rewards businesses with more positive reviews while scaling by reliable volume
- Uses Wilson lower bound to downweight small-sample uncertainty
- Favors recently active businesses with an exponential decay

##### **User Rankings - 3-Factor Quality Score**
```python
# Simplified 3-factor scoring system
ranking_score = (useful_comments × 0.5) + (total_feedbacks × 0.3) + (recency_bonus × 0.2)
```

**Components:**
- **Useful Comments (50%)**: Only relevant, context-aware feedbacks count
- **Total Feedbacks (30%)**: Overall activity and engagement
- **Recency Bonus (20%)**: Recent activity gets bonus points
  - Within 7 days: 2.0 points (maximum)
  - Within 30 days: 1.0 points (medium)
  - Over 30 days: 0.2 points (minimum)

**AI-Powered Usefulness Detection:**
- Context-aware analysis of feedback relevance to business type
- Filters out irrelevant reviews (e.g., tech reviews for restaurants)
- Ensures only helpful, actionable feedback counts toward ranking

##### **Browse Businesses Ordering - Server-side Bayesian**
- The Browse Businesses page now requests server-side Bayesian ordering via `GET /Business/business/?order=bayesian`.
- The backend computes a Bayesian score using non-spam averages and counts (global mean fallback and category-based minimum votes) and returns businesses pre-ordered.
- No rank labels are displayed; cards and UI remain unchanged.

```python
# Client-side Bayesian formula used for ordering
# (C × m + R × n) / (m + n)
# C = global mean rating (fallback if little data)
# m = minimum votes (category-adjusted prior strength)
# R = item (business) average rating
# n = item (business) review count
bayesian_score = (C * m + R * n) / (m + n)
```

Why it is used (problems it solves):
- Cold‑start fairness: prevents a few high ratings from pushing a new business unrealistically high by blending with the global mean (prior).
- Exploration–exploitation balance: encourages showing promising new businesses (exploration) while still favoring reliably well‑rated ones with more reviews (exploitation) as n grows.
- Robustness to noise and gaming: requires sustained positive feedback to outrank incumbents; isolated spikes have limited effect.
- Comparable across volumes: normalizes quality and quantity so low‑volume and high‑volume businesses are compared more fairly.

## 🔄 Working Mechanism

### 1. **User Journey**

#### **Registration & Onboarding**
1. User registers with email/username
2. Profile completion with profession and location
3. Email verification process
4. Access to feedback system

#### **Business Discovery**
1. Browse businesses by category
2. Search and filter functionality
3. View business profiles and ratings
4. Access business contact information

#### **Feedback Submission**
1. Select business to review
2. Rate on multiple criteria (1-5 stars)
3. Write detailed review text
4. Upload images (optional)
5. AI processes feedback for sentiment and spam detection
6. Feedback published after moderation

### 2. **Business Owner Journey**

#### **Business Registration**
1. Business owner creates account
2. Registers business with details
3. Uploads business logo and images
4. Sets business category and location
5. Verification process

#### **Analytics Dashboard**
1. Real-time feedback monitoring
2. Sentiment analysis insights
3. Rating trends and statistics
4. AI-generated business summaries with one-click generation
5. Weekly feedback analysis and insights
6. Performance metrics and KPIs
7. Interactive summary update functionality

### 3. **AI Processing Pipeline**

#### **Feedback Analysis**
1. **Text Processing**: Clean and normalize review text
2. **Language Translation**: Convert Nepali to English for analysis
3. **Sentiment Analysis**: Determine emotional tone (Positive/Negative/Neutral)
4. **Profanity Detection**: Filter inappropriate content
5. **Usefulness Classification**: AI determines if feedback is relevant to business type
6. **Spam Detection**: Identify fake or low-quality reviews
7. **Summary Generation**: Create AI-powered business insights

#### **Data Flow**
```
User Feedback → AI Processing → Database Storage → Analytics Dashboard → Business Insights
```

### 4. **Ranking System Workflow**

#### **Business Rankings**
1. Collect all non-spam feedbacks
2. Compute positivity, confidence (Wilson + average rating), and recency
3. Combine into PCR score = 0.5·Positivity + 0.3·QualityConfidence + 0.2·Recency
4. Sort by PCR score
5. Display ranked results

#### **User Rankings**
1. Filter useful feedbacks (AI-determined relevance)
2. Calculate 3-factor scoring metrics
3. Apply weighted scoring (50% useful, 30% total, 20% recency)
4. Compute final ranking score
5. Sort by ranking score
6. Display ranked users with detailed metrics

#### **Browse Businesses Ordering**
1. Request businesses with server-side Bayesian ordering: `GET /Business/business/?order=bayesian`
2. Backend computes Bayesian score from non-spam `avg_rating` and `review_count` (with global mean and category min votes)
3. Render cards in the returned order (no rank labels shown)

### 5. **Security & Data Protection**

#### **Content Security Policy (CSP)**
- Restricts resource loading to trusted sources
- Prevents XSS attacks
- Controls script and style execution

#### **Data Validation**
- Server-side validation for all inputs
- SQL injection protection via Django ORM
- XSS protection through template auto-escaping
- CSRF protection for all forms

#### **Spam Prevention**
- AI-powered spam detection
- Rate limiting for feedback submission
- User verification requirements
- Content moderation system

## 📊 Key Features

### **For Users**
- 🔐 Secure authentication system
- 🏢 Business discovery and browsing
- ⭐ Multi-criteria rating system
- 📝 Detailed review submission
- 📸 Image upload support
- 🏆 Advanced user ranking system with AI-powered usefulness detection
- 📊 Transparent ranking algorithm explanations
- 📱 Responsive mobile design

### **For Business Owners**
- 📈 Real-time analytics dashboard
- 🤖 AI-powered insights and business summaries with one-click generation
- 📊 Advanced sentiment analysis
- 📋 Intelligent feedback management with usefulness filtering
- 🎯 Performance metrics and ranking explanations
- 📱 Mobile-responsive interface
- 🔄 Interactive summary update functionality
- 📅 Weekly feedback analysis and insights

### **For Administrators**
- 👥 User management
- 🏢 Business verification
- 🛡️ Content moderation
- 📊 System analytics
- 🔧 Configuration management

## 🔗 API Endpoints

### **Authentication**
- `POST /auth/register/` - User registration
- `POST /auth/login/` - User login
- `POST /auth/logout/` - User logout
- `GET /auth/profile/` - User profile

### **Business Management**
- `GET /Business/business/` - List businesses
- `POST /Business/business/` - Create business
- `GET /Business/business/{id}/` - Business details
- `GET /Business/business/rankings/` - Business rankings
- `GET /Business/business/rankings/categories/` - Category rankings

### **Feedback System**
- `GET /Feedback/feedback/` - List feedbacks
- `POST /Feedback/feedback/` - Submit feedback
- `GET /Feedback/feedback/{id}/` - Feedback details

### **User Management**
- `GET /User/user/` - List users
- `GET /User/user/{id}/` - User details
- `GET /User/user/rankings/` - User rankings

### **AI Services**
- `POST /AI/sentiment/` - Sentiment analysis
- `POST /AI/translate/` - Text translation
- `POST /AI/summary/` - Generate business summary
- `POST /AI/usefulness/` - Feedback usefulness classification
- `POST /auth/generate-ai-summary/` - Generate/update business AI summary

## 🎨 Frontend Features

### **Modern UI/UX**
- Responsive design for all devices
- Smooth animations and transitions
- Interactive hover effects
- Loading states and feedback
- Toast notifications

### **Data Visualization**
- Chart.js integration for analytics
- Real-time data updates
- Interactive charts and graphs
- Export functionality

### **User Experience**
- Intuitive navigation
- Advanced search and filtering
- Pagination for large datasets
- Clickable ranking cards with detailed information
- Interactive info buttons explaining ranking algorithms
- Modal dialogs and forms
- Professional, emoji-free interface design

## 🚀 Performance Optimizations

### **Database**
- Efficient query optimization
- Proper indexing
- Database connection pooling
- Query caching

### **Frontend**
- Minified CSS and JavaScript
- Image optimization
- Lazy loading
- CDN integration ready

### **Backend**
- Django caching framework
- Efficient serialization
- Pagination for large datasets
- Background task processing

## 🛡️ Security Features

- **Authentication**: Secure user authentication
- **Authorization**: Role-based access control
- **Data Protection**: Input validation and sanitization
- **CSRF Protection**: Cross-site request forgery prevention
- **XSS Protection**: Cross-site scripting prevention
- **SQL Injection Protection**: Parameterized queries
- **Content Security Policy**: Resource loading restrictions

## 📱 Mobile Responsiveness

- Bootstrap 5 responsive grid system
- Mobile-first design approach
- Touch-friendly interface
- Optimized for all screen sizes
- Progressive Web App ready

## 🔧 Development

```bash
# Run tests
python manage.py test

# Check system
python manage.py check

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run development server
python manage.py runserver
```

## 🆕 Recent Updates & Improvements

### **Business Rating System Fixes**
- **Fixed Rating Display**: Businesses now show correct average star ratings instead of 0 stars
- **Automatic Rating Updates**: Business ratings update automatically when new feedback is added
- **Real-time Calculations**: Average ratings are calculated from non-spam feedbacks only
- **Improved Data Accuracy**: Ensures business profiles display accurate rating information

### **Enhanced User Profile System**
- **Public User Profiles**: Added dedicated public profile pages for users
- **Clickable Usernames**: Usernames in feedback are now clickable and redirect to user profiles
- **Secure Profile Access**: Replaced insecure API endpoints with proper frontend profile pages
- **Profile Information Display**: Shows user details, statistics, and their feedback history
- **Business Name Links**: User feedbacks show clickable business names instead of IDs

### **AI-Powered Feedback Usefulness Detection**
- **Context-Aware Analysis**: AI determines if feedback is relevant to the business type
- **Quality Filtering**: Only useful, actionable feedbacks count toward user rankings
- **Business-Specific Relevance**: Prevents irrelevant reviews (e.g., tech reviews for restaurants)
- **Improved Ranking Accuracy**: Ensures rankings reflect actual value to the community

### **Enhanced User Ranking System**
- **Simplified 3-Factor Algorithm**: 50% useful comments, 30% total feedbacks, 20% recency
- **Transparent Scoring**: Clear explanations of how rankings are calculated
- **Fair & Balanced**: Rewards both quality and activity appropriately
- **Real-time Updates**: Rankings update automatically with new feedback

### **Professional UI/UX Improvements**
- **Info Buttons**: Interactive explanations of ranking algorithms
- **Clean Design**: Removed emojis for professional appearance
- **Consistent Styling**: Unified design across all ranking pages
- **Better Accessibility**: Clear, readable interface elements
- **Fixed Profile Images**: Ensured all profile images display as perfect circles
- **Improved Visual Consistency**: Standardized profile image styling across the platform

### **Technical Enhancements**
- **Groq LLM Integration**: Faster, more efficient AI processing
- **Database Optimization**: Improved query performance for rankings
- **Error Handling**: Better error management and user feedback
- **Code Quality**: Cleaner, more maintainable codebase
- **Sentiment Analysis Fixes**: Resolved issues with sentiment classification accuracy
- **Feedback Serialization**: Enhanced feedback data to include usernames for better display

### **AI Summary Generation System**
- **One-Click Summary Generation**: Interactive button for generating AI-powered business summaries
- **Weekly Analysis**: Comprehensive weekly feedback analysis with actionable insights
- **Rate Limit Handling**: Intelligent fallback system when AI service limits are reached
- **Real-time Updates**: Dynamic summary generation with loading states and error handling
- **Professional Interface**: Clean, user-friendly summary generation interface
- **Contextual Insights**: AI-generated summaries include sentiment analysis, key themes, and strategic recommendations

## 📄 License
MIT License

---

**BusinessFeedback** - Empowering businesses through intelligent feedback management with AI-powered insights and advanced ranking algorithms.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For support and questions, please contact the development team or create an issue in the repository.