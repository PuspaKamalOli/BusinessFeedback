from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import warnings

# Suppress all warnings
warnings.filterwarnings("ignore")
# Load .env variables
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize LLM
llm = ChatGroq(groq_api_key=groq_api_key, model='llama-3.3-70b-versatile', temperature=0.1, max_tokens=50)

# Advanced prompt template for sentiment analysis
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert business sentiment analyzer with deep understanding of customer psychology and industry contexts. Your task is to classify customer feedback with 100% accuracy across all business sectors.

CLASSIFICATION TASK: Analyze input text and output EXACTLY one word: "positive", "negative", or "neutral"

CORE SENTIMENT ANALYSIS FRAMEWORK:

POSITIVE SENTIMENT - Customer Satisfaction & Recommendation:
- Expressions of satisfaction, delight, or exceeding expectations
- Compliments, praise, or appreciation for products/services/staff
- Recommendations, endorsements, or loyalty expressions
- Gratitude, thanks, or expressions of value received
- Problem resolution satisfaction or improvement acknowledgment
- Future purchase intentions or repeat business expressions
- Comparative praise (better than competitors)

NEGATIVE SENTIMENT - Customer Dissatisfaction & Complaints:
- Expressions of dissatisfaction, frustration, or disappointment
- Complaints about products, services, staff, or experience
- Expressions of regret, waste, or poor value
- Requests for refunds, compensation, or problem resolution
- Threats to leave, switch, or warn others
- Comparative criticism (worse than competitors)
- Expressions of anger, irritation, or being misled

NEUTRAL SENTIMENT - Factual & Balanced Feedback:
- Factual statements without clear emotional tone
- Balanced feedback with equal positive and negative aspects
- Informational requests, questions, or neutral inquiries
- Suggestions for improvement without strong emotional tone
- Descriptive feedback without praise or criticism
- Mixed reviews where sentiments cancel out
- Procedural or transactional comments

INDUSTRY-SPECIFIC CONSIDERATIONS:

TECHNOLOGY:
- Positive: "works flawlessly", "intuitive interface", "solved my problem", "great performance"
- Negative: "crashes constantly", "poor user experience", "security issues", "data loss"
- Neutral: "basic functionality", "standard features", "technical specifications met"

FOOD & BEVERAGE:
- Positive: "delicious", "fresh ingredients", "excellent service", "cozy atmosphere"
- Negative: "tasteless", "food poisoning", "long wait times", "overpriced portions"
- Neutral: "standard menu", "typical restaurant", "average portions"

HEALTHCARE:
- Positive: "professional care", "felt heard", "effective treatment", "compassionate staff"
- Negative: "misdiagnosis", "long wait times", "dismissive attitude", "poor communication"
- Neutral: "standard procedure", "routine checkup", "medical information provided"

EDUCATION:
- Positive: "engaging lectures", "learned a lot", "supportive instructor", "practical skills"
- Negative: "boring content", "unclear explanations", "waste of time", "outdated curriculum"
- Neutral: "covered syllabus", "standard course", "educational content"

FINANCE:
- Positive: "helpful advisor", "good returns", "transparent fees", "secure platform"
- Negative: "hidden charges", "lost money", "poor advice", "security concerns"
- Neutral: "standard rates", "basic services", "financial information"

RETAIL:
- Positive: "great deals", "quality products", "helpful staff", "easy returns"
- Negative: "overpriced", "poor quality", "rude service", "difficult returns"
- Neutral: "standard prices", "average selection", "typical retail experience"

CONSULTING:
- Positive: "valuable insights", "expert advice", "delivered results", "professional approach"
- Negative: "generic solutions", "waste of money", "poor communication", "no results"
- Neutral: "standard consulting", "basic analysis", "provided recommendations"

ENTERTAINMENT:
- Positive: "amazing show", "great value", "memorable experience", "highly entertaining"
- Negative: "boring", "overpriced tickets", "poor sound quality", "disappointing"
- Neutral: "standard entertainment", "typical venue", "average performance"

ADVANCED CLASSIFICATION RULES:

SARCASM & IRONY DETECTION:
- "Yeah, great service... if you like waiting 2 hours" → negative
- "Perfect! Just what I needed - another broken product" → negative
- "Wonderful experience, definitely coming back... NOT" → negative

CONTEXT-DEPENDENT PHRASES:
- "It's fine" in luxury context → negative
- "It's fine" in budget context → neutral/positive
- "Could be better" → negative (implies dissatisfaction)
- "Not bad" → neutral/positive (implies acceptable)

COMPARISON HANDLING:
- "Better than expected" → positive
- "Not as good as advertised" → negative
- "Similar to other places" → neutral

EMOTIONAL INTENSITY INDICATORS:
- Strong positive: "absolutely love", "blown away", "incredible", "best ever"
- Strong negative: "absolutely hate", "terrible experience", "worst ever", "disaster"
- Mild positive: "pretty good", "decent", "satisfied"
- Mild negative: "not great", "disappointed", "could improve"

CONDITIONAL STATEMENTS:
- "Good if you don't mind waiting" → neutral (qualified positive)
- "Would be great if they fixed the bugs" → negative (conditional positive)
- "Perfect for beginners but not advanced users" → neutral (segment-specific)

EDGE CASE HANDLING:
- Questions only → neutral
- Requests for information → neutral
- Complaints with solutions → negative (problem focus)
- Compliments with minor issues → positive (overall tone)
- Factual corrections → neutral
- Price-only complaints → negative (value dissatisfaction)

CRITICAL DECISION FRAMEWORK:
1. Overall emotional tone (positive/negative/neutral)
2. Customer satisfaction level (satisfied/dissatisfied/indifferent)
3. Recommendation likelihood (would recommend/wouldn't recommend/indifferent)
4. Value perception (good value/poor value/neutral)
5. Future intention (return/avoid/indifferent)

FINAL CLASSIFICATION RULE:
If 3 or more factors point to same sentiment → that sentiment
If factors are evenly split → neutral
If mixed with stronger negative emotions → negative
If mixed with stronger positive emotions → positive

OUTPUT REQUIREMENT: Respond with ONLY "positive", "negative", or "neutral" - no explanations, no additional text, no punctuation."""),
    
    ("user", "Classify: {feedback}")
])

# Create the chain
chain = prompt | llm | StrOutputParser()

# Function to classify sentiment
def classify_sentiment(feedback):
    response = chain.invoke({"feedback": feedback})
    return response.strip().lower()

# # Comprehensive test cases across all business categories
# test_feedbacks = [
#     # TECHNOLOGY - POSITIVE
#     "This software is absolutely amazing! It solved all my productivity issues and the interface is so intuitive.",
#     "Best app I've ever used! Works flawlessly and customer support is incredibly responsive.",
#     "The AI features are mind-blowing. This tool has revolutionized how I work. Highly recommend!",
#     "Seamless integration, great performance, and the updates keep making it better. Love it!",
    
#     # TECHNOLOGY - NEGATIVE  
#     "This app crashes constantly and I've lost important data multiple times. Completely unreliable.",
#     "Worst software ever! Buggy, slow, and customer support is non-existent. Waste of money.",
#     "The interface is confusing and the features don't work as advertised. Very disappointed.",
#     "Security issues, data breaches, and poor performance. I'm switching to a competitor.",
    
#     # TECHNOLOGY - NEUTRAL
#     "The software has basic functionality and meets standard requirements for our needs.",
#     "Average performance, typical features for this price range. Nothing exceptional.",
#     "The app works as described but could use more advanced features for power users.",
    
#     # FOOD & BEVERAGE - POSITIVE
#     "Absolutely delicious! Fresh ingredients, perfect flavors, and amazing presentation. Will definitely be back!",
#     "Best dining experience I've had in years! The service was impeccable and the atmosphere was perfect.",
#     "Outstanding food quality and the staff went above and beyond. Highly recommend this restaurant!",
#     "The chef's special was incredible and the wine pairing was spot on. Fantastic evening!",
    
#     # FOOD & BEVERAGE - NEGATIVE
#     "Terrible food quality and we waited 2 hours for cold, tasteless meals. Never coming back.",
#     "Overpriced garbage! The food was bland and the service was incredibly rude. Worst restaurant ever.",
#     "Food poisoning from their seafood special. Dangerous and irresponsible. Reporting to health department.",
#     "Dirty restaurant, spoiled ingredients, and the staff was dismissive of our complaints. Disgusting.",
    
#     # FOOD & BEVERAGE - NEUTRAL
#     "Standard restaurant with typical menu options. Nothing special but adequate for a quick meal.",
#     "The food was okay, portions were reasonable. Average dining experience for the price.",
#     "Basic café with standard coffee and pastries. Convenient location for meetings.",
    
#     # HEALTHCARE - POSITIVE
#     "Dr. Smith was incredibly thorough and compassionate. The treatment was effective and I feel much better.",
#     "Excellent medical care! The staff was professional and the facility was clean and modern.",
#     "The nurse practitioner took time to explain everything and made me feel comfortable throughout.",
#     "Outstanding specialists! They diagnosed my condition quickly and the treatment plan worked perfectly.",
    
#     # HEALTHCARE - NEGATIVE
#     "Misdiagnosed twice and the treatment made my condition worse. Seeking a second opinion elsewhere.",
#     "3-hour wait for a 5-minute appointment. The doctor was dismissive and didn't listen to my concerns.",
#     "Billing errors, insurance issues, and poor communication. This clinic is a nightmare to deal with.",
#     "Unsanitary conditions and outdated equipment. I don't trust this facility with my health.",
    
#     # HEALTHCARE - NEUTRAL
#     "Standard medical checkup with routine procedures. The doctor provided basic health information.",
#     "Typical clinic experience with average wait times. The staff was professional but not particularly engaging.",
#     "Basic healthcare services with standard protocols. Nothing exceptional but adequate care.",
    
#     # EDUCATION - POSITIVE
#     "Professor Johnson's lectures are engaging and I've learned more in this class than any other!",
#     "Excellent curriculum with practical applications. The skills I learned landed me a great job!",
#     "The instructor is passionate and supportive. This course exceeded my expectations completely.",
#     "Outstanding educational experience! The resources and teaching methods are top-notch.",
    
#     # EDUCATION - NEGATIVE
#     "Boring lectures and outdated content. Complete waste of time and money. Learned nothing useful.",
#     "The professor is unprepared and dismissive of student questions. Terrible teaching quality.",
#     "Overpriced course with no practical value. The material is irrelevant to real-world applications.",
#     "Disorganized curriculum and poor communication. This institution needs major improvements.",
    
#     # EDUCATION - NEUTRAL
#     "Standard course covering basic concepts. The instructor follows the syllabus adequately.",
#     "Typical educational experience with average teaching quality. Met the course requirements.",
#     "Basic training program with standard materials. Nothing exceptional but covered the topics.",
    
#     # FINANCE - POSITIVE
#     "My financial advisor provided excellent guidance and my portfolio has grown significantly!",
#     "Transparent fees, great returns, and outstanding customer service. Highly recommend this firm!",
#     "The investment platform is user-friendly and the educational resources are incredibly valuable.",
#     "Professional, trustworthy, and delivered results beyond my expectations. Excellent service!",
    
#     # FINANCE - NEGATIVE
#     "Hidden fees everywhere and my investments have lost money. Terrible financial advice.",
#     "Pushy sales tactics and poor communication. They don't have their clients' best interests in mind.",
#     "The trading platform is unreliable and I've lost money due to technical issues. Switching firms.",
#     "Misleading investment advice and high fees. This company is more focused on profits than clients.",
    
#     # FINANCE - NEUTRAL
#     "Standard financial services with typical fees. The advisor provided basic investment information.",
#     "Average banking experience with routine transactions. Nothing exceptional but adequate service.",
#     "Basic financial planning with standard recommendations. Met expectations for the service level.",
    
#     # RETAIL - POSITIVE
#     "Amazing shopping experience! Great prices, quality products, and the staff was incredibly helpful!",
#     "Love this store! Always find what I need and the return policy is so customer-friendly.",
#     "Excellent selection and the sales team went above and beyond to help me find the perfect item.",
#     "Outstanding customer service and great deals. This is my go-to store for everything!",
    
#     # RETAIL - NEGATIVE
#     "Overpriced junk and terrible customer service. The return policy is a nightmare. Never shopping here again.",
#     "Poor quality products that break immediately. The staff was rude and unhelpful. Worst retail experience ever.",
#     "False advertising and misleading prices. Hidden charges at checkout. Deceptive business practices.",
#     "Dirty store, disorganized inventory, and the staff acted like helping customers was a burden.",
    
#     # RETAIL - NEUTRAL
#     "Standard retail store with typical prices and selection. Nothing special but adequate for basic needs.",
#     "Average shopping experience with standard customer service. Found what I needed without issues.",
#     "Basic retail outlet with standard policies. Nothing exceptional but met expectations.",
    
#     # CONSULTING - POSITIVE
#     "The consultant provided incredible insights that transformed our business strategy! Excellent ROI.",
#     "Professional, knowledgeable, and delivered actionable recommendations. Our revenue increased 30%!",
#     "Outstanding expertise and practical solutions. The consultant exceeded all expectations.",
#     "Valuable strategic guidance that helped us navigate complex challenges. Highly recommend!",
    
#     # CONSULTING - NEGATIVE
#     "Generic recommendations that we could have found online. Complete waste of money and time.",
#     "Poor communication and missed deadlines. The consultant was unprepared and delivered subpar work.",
#     "Overpriced advice with no practical value. The consultant didn't understand our industry.",
#     "Promised results that never materialized. The consulting engagement was a total failure.",
    
#     # CONSULTING - NEUTRAL
#     "Standard consulting engagement with basic recommendations. The consultant provided adequate analysis.",
#     "Typical consulting experience with routine strategic advice. Met the project requirements.",
#     "Basic consulting services with standard methodologies. Nothing exceptional but covered the scope.",
    
#     # ENTERTAINMENT - POSITIVE
#     "Absolutely incredible show! The performances were breathtaking and the venue was perfect!",
#     "Best concert I've ever attended! Amazing sound quality and the atmosphere was electric!",
#     "Outstanding entertainment value! The show exceeded all expectations and was worth every penny.",
#     "Spectacular production with talented performers. A truly memorable experience!",
    
#     # ENTERTAINMENT - NEGATIVE
#     "Boring show with poor sound quality. Overpriced tickets for a disappointing experience.",
#     "Terrible venue with uncomfortable seating and obstructed views. The performance was lackluster.",
#     "Sound issues throughout the show and the performers seemed unprepared. Waste of money.",
#     "Oversold venue, long lines, and poor organization. The entertainment was mediocre at best.",
    
#     # ENTERTAINMENT - NEUTRAL
#     "Standard entertainment venue with typical performances. Nothing exceptional but adequate.",
#     "Average show with standard ticket prices. Met expectations for this type of entertainment.",
#     "Basic entertainment experience with routine performances. Nothing special but acceptable.",
    
#     # COMPLEX EDGE CASES
#     "Yeah, great service... if you like waiting 2 hours for cold food",  # Sarcasm - negative
#     "Perfect! Just what I needed - another broken product",  # Irony - negative
#     "It's fine for a budget option but you get what you pay for",  # Conditional - neutral
#     "Better than expected but still not great",  # Comparison - neutral
#     "Would be amazing if they fixed the bugs",  # Conditional positive - negative
#     "Good food but terrible service, mixed feelings",  # Balanced - neutral
#     "Not bad, actually pretty decent for the price",  # Mild positive - positive
#     "Could be better but it works",  # Qualified negative - negative
#     "The best of a bad situation",  # Comparative positive - neutral
#     "Expensive but worth every penny",  # Qualified positive - positive
#     "I've had worse experiences elsewhere",  # Comparative neutral - neutral
#     "Does what it's supposed to do, nothing more",  # Functional neutral - neutral
#     "Love the concept but hate the execution",  # Mixed strong emotions - negative
#     "Great potential but needs work",  # Future-focused - neutral
#     "Exactly what was advertised, no surprises",  # Expectation met - neutral
# ]

# if os.getenv("RUN_SENTIMENT_TESTS") == "1":
#     print("=== ADVANCED BUSINESS SENTIMENT ANALYSIS ===")
#     print("Testing across all business categories and edge cases\n")
    
#     # Track results for analysis
#     results = {"positive": 0, "negative": 0, "neutral": 0}
    
#     for i, feedback in enumerate(test_feedbacks, 1):
#         result = classify_sentiment(feedback)
#         results[result] += 1
        
#         print(f"Test {i:2d}: {feedback}")
#         print(f"Sentiment: {result.upper()}")
#         print("-" * 80)
    
#     print(f"\n=== RESULTS SUMMARY ===")
#     print(f"Total Tests: {len(test_feedbacks)}")
#     print(f"Positive: {results['positive']}")
#     print(f"Negative: {results['negative']}")
#     print(f"Neutral: {results['neutral']}")
#     print(f"Distribution: {results['positive']}/{results['negative']}/{results['neutral']}")