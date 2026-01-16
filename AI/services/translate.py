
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
llm = ChatGroq(groq_api_key=groq_api_key, model='llama-3.3-70b-versatile', temperature=0.1, max_tokens=150)

# Prompt for language detection
lang_prompt = ChatPromptTemplate.from_messages([
    ("system", """
        You are an expert in language detection. Determine if the provided text is in English or Nepali. 
        Return only the language code: 'en' for English or 'ne' for Nepali, without any additional notes or explanations.
    """),
    ("user", "{text}")
])

# Prompt for translation (unchanged)
translate_prompt = ChatPromptTemplate.from_messages([
    ("system", """
        You are an expert translator specializing in Nepali to English translation for a business feedback platform called BizFeedBack. 
        Translate the provided Nepali text into natural, accurate, and contextually appropriate English, preserving the tone, intent, and cultural nuances. 
        Handle feedback-related text, including user reviews, spam, profanity, and business interactions, with sensitivity to sentiment (positive, negative, neutral). 
        Return only the translated text without any additional notes, explanations, or commentary.
    """),
    ("user", "{text}")
])

lang_chain = lang_prompt | llm | StrOutputParser()
translate_chain = translate_prompt | llm | StrOutputParser()

def translate_text(text):
    # Detect language
    detected_lang = lang_chain.invoke({"text": text})
    
    # If English, return as is; if Nepali, translate to English
    if detected_lang == 'en':
        return text
    elif detected_lang == 'ne':
        result = translate_chain.invoke({"text": text})
        return result
    else:
        return "Language not supported"

# Expanded test cases for BizFeedBack (15 cases, with added English cases)
# test_cases = [
#     {
#         "input": "यो रेस्टुरेन्टको खाना धेरै स्वादिष्ट छ, र सेवा पनि उत्कृष्ट छ।",
#         "expected": "The food at this restaurant is very delicious, and the service is also excellent."
#     },
#     {
#         "input": "यो कम्पनीको उत्पादन बेकार छ, बारम्बार बिग्रन्छ।",
#         "expected": "This company's product is useless and breaks repeatedly."
#     },
#     {
#         "input": "कृपया यो लिंकमा क्लिक गर्नुहोस्: www.spamlink.com, सस्तो सामान पाउनुहोस्!",
#         "expected": "Please click on this link: www.spamlink.com, get cheap items!"
#     },
#     {
#         "input": "यो ठाउँमा कर्मचारीहरूको व्यवहार निकै खराब छ, गाली गर्छन्।",
#         "expected": "The behavior of the staff at this place is very bad; they use abusive language."
#     },
#     {
#         "input": "यो कफी शपको वातावरण शान्त र आरामदायी छ, तर कफीको मूल्य अलि महँगो छ।",
#         "expected": "The atmosphere of this coffee shop is calm and relaxing, but the coffee is a bit expensive."
#     },
#     {
#         "input": "हाम्रो गाउँको यो पसल सधैं सफा र व्यवस्थित हुन्छ, तर कर्मचारीहरूले ग्राहकलाई बेवास्ता गर्छन्।",
#         "expected": "This shop in our village is always clean and well-organized, but the staff often ignore customers."
#     },
#     {
#         "input": "यो होटलमा बस्दा मलाई कुनै विशेष अनुभव भएन, तर खाना स्वादिष्ट थियो।",
#         "expected": "Staying at this hotel, I didn’t have any special experience, but the food was delicious."
#     },
#     {
#         "input": "कृपया हाम्रो नयाँ उत्पादनको बारेमा आफ्नो राय दिनुहोस्, हामी तपाईंको सुझावलाई महत्व दिन्छौं।",
#         "expected": "Please share your opinion about our new product; we value your suggestions."
#     },
#     {
#         "input": "यो सर्भिस एकदमै ढिलो छ, म निराश भएँ! कृपया सुधार गर्नुहोस्!!!",
#         "expected": "This service is extremely slow, I’m disappointed! Please improve!!!"
#     },
#     {
#         "input": "यो कम्पनीको ग्राहक सेवा उत्कृष्ट छ, तर डेलिभरी समय धेरै लामो छ। मलाई यो मनपर्छ, तर सुधारको आवश्यकता छ।",
#         "expected": "This company’s customer service is excellent, but the delivery time is too long. I like it, but improvement is needed."
#     },
#     {
#         "input": "हात्तीको देखासिकी, बाँदरको चाल! यो कम्पनीले अरूको नक्कल गरेर बिग्रियो।",
#         "expected": "Imitating an elephant, the monkey stumbles! This company failed by copying others."
#     },
#     {
#         "input": "यो पसलको सामान गुणस्तरीय छ, तर तिनीहरूको रिटर्न नीति स्पष्ट छैन, जसले मलाई अलमलमा पारेको छ।",
#         "expected": "The items in this shop are of high quality, but their return policy is unclear, which has confused me."
#     },
#     {
#         "input": "यो रेस्टुरेन्टमा खाना खानु भनेको हिमालको काखमा बसेर आनन्द लिनुजस्तै हो।",
#         "expected": "Eating at this restaurant is like sitting in the lap of the Himalayas and enjoying bliss."
#     },
#     {
#         "input": "यो एपको प्रयोगकर्ता इन्टरफेस धेरै जटिल छ, तर सुविधाहरू प्रभावकारी छन्। कृपया इन्टरफेसलाई सरल बनाउनुहोस्।",
#         "expected": "The user interface of this app is very complex, but the features are impressive. Please simplify the interface."
#     },
#     {
#         "input": "हामीले यो कम्पनीको सेवा प्रयोग गर्यौं, तर बारम्बार प्राविधिक समस्याहरूले हामीलाई निराश बनायो। कृपया यी समस्याहरू समाधान गर्नुहोस्।",
#         "expected": "We used this company’s service, but repeated technical issues disappointed us. Please resolve these issues."
#     },
#     {
#         "input": "This restaurant has great food and excellent service.",
#         "expected": "This restaurant has great food and excellent service."
#     },
#     {
#         "input": "The product is faulty and needs improvement.",
#         "expected": "The product is faulty and needs improvement."
#     }
# ]

# # Run translations and print results
# for case in test_cases:
#     translation = translate_text(case["input"])
#     print(f"Input: {case['input']}")
#     print(f"Expected: {case['expected']}")
#     print(f"Actual: {translation}\n")