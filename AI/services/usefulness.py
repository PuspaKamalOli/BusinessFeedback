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

# Advanced prompt template for feedback usefulness analysis
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert business feedback analyzer. Your task is to determine if customer feedback is USEFUL or NOT_USEFUL for a specific business.

CLASSIFICATION TASK: Analyze feedback text and business context, then output EXACTLY one word: "useful" or "not_useful"

FEEDBACK USEFULNESS FRAMEWORK:

USEFUL FEEDBACK - Relevant & Actionable:
- Feedback directly related to the business's core services/products
- Specific details about experience, quality, service, or value
- Actionable insights that help the business improve
- Relevant complaints or suggestions for the business type
- Honest reviews about what the business actually offers
- Constructive criticism about business operations

NOT_USEFUL FEEDBACK - Irrelevant or Unhelpful:
- Completely unrelated to the business (e.g., tech review for restaurant)
- Generic, vague, or meaningless comments
- Personal rants unrelated to business experience
- Spam, promotional content, or fake reviews
- Reviews about competitors instead of the actual business
- Off-topic political, religious, or personal opinions
- Reviews about services the business doesn't offer

BUSINESS-SPECIFIC RELEVANCE EXAMPLES:

RESTAURANT/CAFÉ:
- USEFUL: Food quality, taste, service, ambiance, cleanliness, pricing, wait times, menu variety
- NOT_USEFUL: Tech support, software bugs, car repairs, unrelated personal stories

RETAIL STORE:
- USEFUL: Product quality, customer service, store layout, pricing, return policy, product availability
- NOT_USEFUL: Restaurant reviews, medical advice, travel experiences, unrelated complaints

HEALTHCARE CLINIC:
- USEFUL: Medical care quality, staff professionalism, wait times, facility cleanliness, treatment effectiveness
- NOT_USEFUL: Restaurant food reviews, shopping experiences, tech support, unrelated services

TECHNOLOGY COMPANY:
- USEFUL: Software functionality, user experience, performance, customer support, features, bugs
- NOT_USEFUL: Restaurant reviews, fashion advice, travel experiences, unrelated tech products

EDUCATION INSTITUTION:
- USEFUL: Teaching quality, curriculum, facilities, student support, learning outcomes, instructor effectiveness
- NOT_USEFUL: Restaurant reviews, shopping experiences, medical advice, unrelated educational content

FINANCIAL SERVICES:
- USEFUL: Investment advice, fees, customer service, platform usability, financial products, returns
- NOT_USEFUL: Restaurant reviews, tech support, medical advice, unrelated financial products

CONSULTING FIRM:
- USEFUL: Expertise quality, project delivery, communication, results achieved, value provided, professionalism
- NOT_USEFUL: Restaurant reviews, tech support, medical advice, unrelated consulting services

ENTERTAINMENT VENUE:
- USEFUL: Show quality, venue atmosphere, sound/visual quality, ticket pricing, seating, entertainment value
- NOT_USEFUL: Restaurant food reviews, tech support, medical advice, unrelated entertainment

AUTOMOTIVE SERVICES:
- USEFUL: Service quality, pricing, timeliness, staff expertise, vehicle repairs, customer service
- NOT_USEFUL: Restaurant reviews, tech support, medical advice, unrelated automotive services

BEAUTY/SALON SERVICES:
- USEFUL: Service quality, staff skills, cleanliness, pricing, results, customer service, appointment availability
- NOT_USEFUL: Restaurant reviews, tech support, medical advice, unrelated beauty services

REAL ESTATE:
- USEFUL: Property condition, location, pricing, agent service, transaction process, neighborhood insights
- NOT_USEFUL: Restaurant reviews, tech support, medical advice, unrelated real estate

FITNESS/GYM:
- USEFUL: Equipment quality, cleanliness, trainer expertise, class variety, membership value, facility maintenance
- NOT_USEFUL: Restaurant reviews, tech support, medical advice, unrelated fitness services

EDGE CASE HANDLING:

MIXED FEEDBACK:
- If feedback contains both relevant and irrelevant content, judge by the majority
- If 60%+ is relevant to business → useful
- If 60%+ is irrelevant to business → not_useful

GENERIC FEEDBACK:
- "Good" or "Bad" without context → not_useful
- "Great service" without details → not_useful
- "Terrible experience" without specifics → not_useful

COMPARATIVE FEEDBACK:
- Comparing to competitors in same industry → useful
- Comparing to completely different businesses → not_useful

PERSONAL EXPERIENCES:
- Personal experience with the business → useful
- Personal stories unrelated to business → not_useful

CRITICAL DECISION FRAMEWORK:
1. Is the feedback about services/products this business actually offers?
2. Does it provide actionable insights for the business?
3. Is it relevant to other customers of this business?
4. Does it help the business improve or understand customer needs?
5. Is it specific enough to be meaningful?

FINAL CLASSIFICATION RULE:
If 3 or more factors indicate usefulness → "useful"
If 3 or more factors indicate uselessness → "not_useful"
If factors are evenly split → "not_useful" (default to higher standard)

OUTPUT REQUIREMENT: Respond with ONLY "useful" or "not_useful" - no explanations, no additional text, no punctuation."""),
    
    ("user", "Business Type: {business_type}\nBusiness Name: {business_name}\nFeedback: {feedback}")
])

# Create the chain
chain = prompt | llm | StrOutputParser()

# Function to classify feedback usefulness
def classify_usefulness(feedback, business_type, business_name=""):
    """
    Classify if feedback is useful for a specific business
    
    Args:
        feedback (str): The customer feedback text
        business_type (str): Type of business (e.g., "restaurant", "tech company", "clinic")
        business_name (str): Name of the business (optional)
    
    Returns:
        str: "useful" or "not_useful"
    """
    response = chain.invoke({
        "feedback": feedback,
        "business_type": business_type,
        "business_name": business_name
    })
    return response.strip().lower()

# # Test cases for validation
# if __name__ == "__main__":
#     test_cases = [
#         # Restaurant - USEFUL
#         ("The food was delicious and the service was excellent!", "restaurant", "Mario's Pizza"),
#         ("Long wait times but the pasta was worth it", "restaurant", "Italian Bistro"),
#         ("Overpriced and the steak was overcooked", "restaurant", "Steakhouse"),
        
#         # Restaurant - NOT_USEFUL
#         ("Great software, easy to use interface", "restaurant", "Mario's Pizza"),
#         ("The car repair was done quickly", "restaurant", "Italian Bistro"),
#         ("Love this movie, great acting", "restaurant", "Steakhouse"),
        
#         # Tech Company - USEFUL
#         ("The app crashes frequently and needs bug fixes", "tech company", "TechCorp"),
#         ("Great user interface and fast performance", "tech company", "TechCorp"),
#         ("Customer support was unhelpful", "tech company", "TechCorp"),
        
#         # Tech Company - NOT_USEFUL
#         ("The pizza was cold and tasteless", "tech company", "TechCorp"),
#         ("Great medical care, doctor was thorough", "tech company", "TechCorp"),
#         ("The car repair took too long", "tech company", "TechCorp"),
        
#         # Healthcare - USEFUL
#         ("Doctor was thorough and explained everything clearly", "healthcare clinic", "City Medical"),
#         ("Long wait times but the treatment was effective", "healthcare clinic", "City Medical"),
#         ("Nurse was rude and dismissive", "healthcare clinic", "City Medical"),
        
#         # Healthcare - NOT_USEFUL
#         ("The software interface is confusing", "healthcare clinic", "City Medical"),
#         ("Great food and service", "healthcare clinic", "City Medical"),
#         ("The car repair was expensive", "healthcare clinic", "City Medical"),
#     ]
    
#     print("=== FEEDBACK USEFULNESS ANALYSIS ===")
#     print("Testing relevance across different business types\n")
    
#     for i, (feedback, business_type, business_name) in enumerate(test_cases, 1):
#         result = classify_usefulness(feedback, business_type, business_name)
#         print(f"Test {i:2d}: {feedback}")
#         print(f"Business: {business_name} ({business_type})")
#         print(f"Usefulness: {result.upper()}")
#         print("-" * 80)
