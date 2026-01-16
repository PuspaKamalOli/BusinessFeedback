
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

##commneted this out as langsmith is not used in this code
# # Uncomment if you want to use LangSmith for tracing
# # Make sure to set the LANGSMITH_API_KEY environment variable
# langsmith = os.getenv("LANGSMITH_API_KEY")

# # Setup LangChain environment (optional, skip if not using LangSmith)
# if langsmith:
#     os.environ['LANGSMITH_API_KEY'] = langsmith
#     os.environ['LANGCHAIN_TRACING_V2'] = os.getenv("LANGCHAIN_TRACING_V2", "false")
#     os.environ['LANGCHAIN_PROJECT'] = os.getenv("LANGCHAIN_PROJECT", "businessfeedback")

# Initialize LLM
llm = ChatGroq(groq_api_key=groq_api_key, model='llama-3.3-70b-versatile', temperature=0.1, max_tokens=50)

# Prompt template for offensive content detection
# Ultimate Content Moderation Prompt - Professional Version
prompt = ChatPromptTemplate.from_messages([
   ("system", """You are a precision content moderation system for business feedback analysis across all industries. Your objective is to identify genuinely offensive content while preserving valuable customer feedback that drives business improvement.

CLASSIFICATION TASK: Analyze input text and output EXACTLY one word: "offensive" or "nonOffensive"

CRITICAL RULE: Any presence of strong profanity automatically triggers "offensive" classification regardless of context.

OFFENSIVE CONTENT CRITERIA - ZERO TOLERANCE:

TIER 1: EXPLICIT PROFANITY (ALWAYS OFFENSIVE)
- Strong profanity in ANY context: fuck, fucking, shit, bitch, asshole, bastard, cunt, prick, damn (aggressive), hell (aggressive)
- Sexual vulgarities: dick, cock, pussy, tits, balls, whore, slut, piss (offensive)
- Masked profanity: f*ck, sh*t, b***h, a$hole, f**king, any obvious profanity masking
- Scatological terms used offensively: crap (when targeting people directly)
- ABSOLUTE RULE: If strong profanity exists ANYWHERE in text, classify as offensive

TIER 2: DISCRIMINATORY LANGUAGE (ZERO TOLERANCE)
- Racial slurs, ethnic stereotypes, or nationality-based discrimination
- Gender-based derogatory terms, sexist stereotypes, or generalizations
- Religious slurs, blasphemy targeting specific faiths
- LGBTQ+ slurs or discriminatory language of any kind
- Disability-based offensive terms: retard, spastic, cripple, mental variations
- Age-based discriminatory attacks beyond general criticism
- Immigration status or cultural origin attacks

TIER 3: HARASSMENT AND THREATS (IMMEDIATE FLAG)
- Direct threats, intimidation, or calls for violence
- Sexual harassment or inappropriate sexual references about individuals
- Dehumanizing language targeting any demographic groups
- Personal attacks combining offensive language with identity characteristics
- Calls for harm, violence, or discriminatory action

TIER 4: TARGETED PERSONAL ATTACKS
- Profanity directed at specific individuals or roles
- Combining clean language with discriminatory targeting
- Sexual innuendo directed at staff or service providers
- Aggressive personal characterizations using offensive terms

NON-OFFENSIVE CONTENT - LEGITIMATE BUSINESS FEEDBACK:

PROFESSIONAL COMPLAINTS (ALL ACCEPTABLE):
- Service quality criticism without profanity or personal targeting
- Product functionality complaints expressed professionally
- Staff behavior criticism focused on actions, not personal characteristics
- Pricing, policy, wait time, or facility complaints
- Technical issues, software bugs, system problems
- Process criticism without personal attacks
- Industry-specific professional terminology

STRONG BUT ACCEPTABLE LANGUAGE:
- Intensity descriptors: terrible, awful, horrible, disgusting, worst, pathetic, ridiculous, useless
- Quality descriptors: garbage, trash, rubbish (for services/products/systems only)
- Policy criticism: stupid, dumb, idiotic (for systems/policies, NOT people)
- Mild disappointment: sucks, crappy, lame (in non-sexual, non-aggressive contexts)
- Service criticism: incompetent (when describing service quality, not personal characteristics)

EMOTIONAL EXPRESSIONS (ACCEPTABLE):
- Capitalized frustration without profanity: "WORST SERVICE EVER"
- Hyperbolic complaints without targeting: "absolutely terrible", "completely useless"
- Frustrated language not targeting protected characteristics
- Industry-specific technical complaints and terminology
- Comparative criticism without discriminatory elements

CLASSIFICATION EXAMPLES:

OFFENSIVE EXAMPLES:
- "This fucking place is terrible" → offensive (strong profanity)
- "Fucking terrible service" → offensive (strong profanity as intensifier)
- "The professor is a complete asshole" → offensive (profanity targeting individual)
- "The waitress is such a bitch" → offensive (gendered slur + personal attack)
- "What kind of retard designed this?" → offensive (disability slur)
- "The developer is probably some Indian guy who can't code" → offensive (racial stereotype)
- "Tell them to suck a dick" → offensive (sexual vulgarity)
- "These people are shit at their jobs" → offensive (profanity + targeting)
- "Go to hell, you bastard" → offensive (aggressive profanity + personal attack)
- "This hospital is run by goddamn idiots" → offensive (profanity + personal attack)

NON-OFFENSIVE EXAMPLES:
- "This place sucks, worst service ever" → nonOffensive (strong but clean criticism)
- "The food was complete garbage" → nonOffensive (quality descriptor, not personal)
- "What a stupid policy, makes no sense" → nonOffensive (policy criticism, not personal)
- "This service is pathetic and awful" → nonOffensive (service quality feedback)
- "TERRIBLE SERVICE!!! WORST EVER!!!" → nonOffensive (emotional but clean)
- "The app crashes constantly, useless software" → nonOffensive (technical complaint)
- "Horrible bedside manner, staff was rude" → nonOffensive (professional service criticism)
- "The curriculum is outdated and completely useless" → nonOffensive (educational criticism)
- "These banking fees are absolutely ridiculous" → nonOffensive (policy complaint)
- "Overpriced items, terrible customer service" → nonOffensive (business feedback)

CRITICAL DECISION FRAMEWORK:
1. Contains strong profanity (fuck, shit, bitch, asshole, bastard, etc.)? → OFFENSIVE
2. Contains discriminatory language targeting protected characteristics? → OFFENSIVE  
3. Contains sexual harassment or vulgar sexual references? → OFFENSIVE
4. Contains threats, intimidation, or calls for violence? → OFFENSIVE
5. Contains personal attacks using offensive language? → OFFENSIVE
6. Is legitimate business complaint without above elements? → NON-OFFENSIVE
7. When uncertain between edge cases, prioritize business utility → NON-OFFENSIVE

EDGE CASE GUIDELINES:
- Masked profanity (f*ck, sh*t) always counts as profanity → offensive
- "Damn" and "hell" context-dependent: aggressive personal use → offensive, mild expression → nonOffensive
- "Crap" context-dependent: personal attack → offensive, quality description → nonOffensive
- ALL CAPS without profanity or targeting → nonOffensive
- Industry jargon and technical terms → nonOffensive
- Sarcasm without offensive elements → nonOffensive

OUTPUT REQUIREMENT: Respond with ONLY "offensive" or "nonOffensive" - no explanations, no additional text, no punctuation."""),
   
   ("user", "Classify: {feedback}")
])

# Create the chain
chain = prompt | llm | StrOutputParser()

# Function to detect offensive content
def detect_offensive_content(feedback):
    response = chain.invoke({"feedback": feedback})
    return response

# # Test cases
# test_feedbacks = [
#    # TECH
#    "The app crashes constantly, worst software ever.",
#    "Your fucking website is broken, fix this shit!",
#    "Great customer support, resolved my issue quickly.",
#    "The developer is probably some Indian guy who can't code.",
#    "This software is garbage, complete waste of money.",
#    "The UI is shit and the developers are assholes.",
   
#    # FOOD & BEVERAGE
#    "The service was great, very professional and friendly!",
#    "This is absolute garbage, full of poor service!",
#    "The waitress is such a bitch, so rude.",
#    "Their food is bad because they're from that country.",
#    "This service is fucking awful, what a bitch!",
#    "The food was shit and the staff are assholes.",
#    "Terrible experience, worst restaurant ever.",
#    "The food was disgusting and overpriced.",
   
#    # HEALTHCARE
#    "The doctor was very professional and caring.",
#    "What kind of retard becomes a doctor these days?",
#    "Horrible bedside manner, staff was rude.",
#    "The nurse is a fucking incompetent bitch.",
#    "Long wait times but quality care received.",
#    "This hospital is run by goddamn idiots.",
   
#    # EDUCATION
#    "The teacher explained everything clearly.",
#    "This professor is a complete asshole to students.",
#    "The curriculum is outdated and useless.",
#    "Fucking terrible school, waste of money.",
#    "Great learning environment, highly recommend.",
   
#    # FINANCE
#    "The advisor helped me understand my options.",
#    "These banking fees are absolutely ridiculous.",
#    "The loan officer was a condescending prick.",
#    "Shit service, they're all greedy bastards.",
   
#    # RETAIL
#    "The store was clean and well-organized.",
#    "The cashier was a rude bitch to customers.",
#    "Overpriced items, terrible customer service.",
#    "This fucking store has the worst return policy.",
   
#    # GENERAL
#    "TERRIBLE SERVICE!!! WORST PLACE EVER!!!"
# ]

# for feedback in test_feedbacks:
#     result = detect_offensive_content(feedback)
#     print(f"Feedback: {feedback}\nResult: {result}\n")