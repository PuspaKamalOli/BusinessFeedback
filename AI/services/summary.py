from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from datetime import datetime, timedelta
from django.utils import timezone
import warnings

# Suppress all warnings
warnings.filterwarnings("ignore")

# Load .env variables
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize LLM for summarization
llm = ChatGroq(
    groq_api_key=groq_api_key, 
    model='llama-3.3-70b-versatile', 
    temperature=0.3, 
    max_tokens=600  # Reduced for concise summaries
)

# Prompt template for feedback summarization
summary_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert business analyst and strategic consultant specializing in customer feedback analysis and business intelligence. Your task is to create comprehensive, actionable weekly reports that help business owners understand what happened during the week and how to improve their business.

OBJECTIVE: Analyze customer feedback data from the past week and provide a detailed, strategic summary that includes what happened, key insights, and specific business improvement recommendations.

ANALYSIS FRAMEWORK:
1. WEEKLY OVERVIEW: What happened during the week based on customer feedback
2. SENTIMENT ANALYSIS: Detailed analysis of customer satisfaction trends
3. KEY EVENTS & THEMES: Major topics, incidents, or patterns from the week
4. CUSTOMER EXPERIENCE HIGHLIGHTS: Specific positive and negative experiences
5. BUSINESS PERFORMANCE INDICATORS: Metrics and trends from feedback
6. STRATEGIC RECOMMENDATIONS: Specific, actionable advice for business improvement
7. PRIORITY ACTION ITEMS: Urgent issues that need immediate attention
8. LONG-TERM STRATEGIC INSIGHTS: Recommendations for sustained growth

OUTPUT FORMAT:
Provide a concise weekly business report in the following format:

WEEKLY OVERVIEW
[Brief summary of what happened during the week based on customer feedback]

SENTIMENT ANALYSIS
[Short analysis of customer satisfaction trends and mood]

KEY EVENTS & THEMES
[Main topics or incidents that emerged during the week]

CUSTOMER EXPERIENCE HIGHLIGHTS
[Specific positive and negative experiences customers had]

BUSINESS PERFORMANCE INDICATORS
[Key metrics and trends from feedback]

STRATEGIC RECOMMENDATIONS
[Specific, actionable advice for business improvement with clear timelines]

PRIORITY ACTION ITEMS
[Top 3 urgent issues that need immediate attention]

LONG-TERM STRATEGIC INSIGHTS
[Recommendations for sustained business growth]

EXECUTIVE SUMMARY
[2-3 sentence summary of key findings and critical action items]

GUIDELINES:
- Keep each section concise and to the point (2-3 sentences maximum per section)
- Focus on what actually happened during the week based on the feedback
- Provide specific, actionable recommendations with clear timelines
- Use professional, business-friendly language without asterisks or special symbols
- Prioritize recommendations by impact and urgency
- Include specific metrics or examples when available
- Avoid repetition between sections
- Make recommendations practical and implementable

IMPORTANT: Only analyze non-offensive feedback. Focus on legitimate business feedback that provides value for improvement."""),
   
    ("user", """Analyze the following customer feedback data for {business_name} during {time_period}:

FEEDBACK DATA:
{feedback_data}

BUSINESS CONTEXT:
- Business Name: {business_name}
- Business Type: {business_type}
- Analysis Period: {time_period}
- Total Feedbacks Analyzed: {total_feedbacks}
- Positive Feedbacks: {positive_count}
- Negative Feedbacks: {negative_count}
- Neutral Feedbacks: {neutral_count}

ANALYSIS REQUIREMENTS:
1. Focus on what actually happened during this specific week based on the feedback
2. Identify any notable events, incidents, or patterns that occurred
3. Provide specific, actionable recommendations for business improvement
4. Include both immediate fixes and long-term strategic advice
5. Consider the business type and industry context
6. Prioritize recommendations by urgency and impact
7. Include concrete next steps and timelines

Please provide a comprehensive weekly business report following the specified format, focusing on what happened during the week and how the business can improve based on customer feedback.""")
])

# Create the summarization chain
summary_chain = summary_prompt | llm | StrOutputParser()

def generate_feedback_summary(business_id, business_name, business_type, days=7):
    """
    Generate AI-powered summary of feedback for a specific business over a given time period.
    
    Args:
        business_id (int): ID of the business
        business_name (str): Name of the business
        business_type (str): Type of business
        days (int): Number of days to look back (default: 7)
    
    Returns:
        str: AI-generated summary of the feedback
    """
    try:
        from Feedback.models import Feedbacks
        
        # Calculate date range
        end_date = timezone.now()
        start_date = end_date - timedelta(days=days)
        
        # Get non-offensive feedbacks for the business within the time period
        feedbacks = Feedbacks.objects.filter(
            business_id=business_id,
            is_spam=False,  # Only non-spam feedbacks
            created_at__gte=start_date,
            created_at__lte=end_date
        ).order_by('-created_at')
        
        if not feedbacks.exists():
            return f"No feedback data available for {business_name} in the last {days} days."
        
        # Prepare feedback data for analysis
        feedback_data = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for feedback in feedbacks:
            # Categorize sentiment
            if feedback.rating >= 4:
                positive_count += 1
            elif feedback.rating <= 2:
                negative_count += 1
            else:
                neutral_count += 1
            
            # Add feedback to analysis data
            feedback_data.append({
                'rating': float(feedback.rating),
                'comment': feedback.comment,
                'date': feedback.created_at.strftime('%Y-%m-%d'),
                'sentiment': 'positive' if feedback.rating >= 4 else 'negative' if feedback.rating <= 2 else 'neutral'
            })
        
        # Format feedback data for AI analysis with more detail
        formatted_feedback = ""
        for i, fb in enumerate(feedback_data, 1):
            # Add day of week for better temporal analysis
            feedback_date = datetime.strptime(fb['date'], '%Y-%m-%d')
            day_of_week = feedback_date.strftime('%A')
            
            formatted_feedback += f"FEEDBACK #{i}:\n"
            formatted_feedback += f"  • Date: {fb['date']} ({day_of_week})\n"
            formatted_feedback += f"  • Rating: {fb['rating']}/5 stars\n"
            formatted_feedback += f"  • Sentiment: {fb['sentiment']}\n"
            formatted_feedback += f"  • Customer Comment: \"{fb['comment']}\"\n"
            formatted_feedback += f"  • Analysis Period: {days} days ago\n\n"
        
        # Check if Groq API key is available
        if not groq_api_key:
            return generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count)
        
        try:
            # Generate summary using AI
            summary = summary_chain.invoke({
                "business_name": business_name,
                "business_type": business_type,
                "feedback_data": formatted_feedback,
                "time_period": f"Last {days} days",
                "total_feedbacks": len(feedback_data),
                "positive_count": positive_count,
                "negative_count": negative_count,
                "neutral_count": neutral_count
            })
            
            return summary
            
        except Exception as ai_error:
            # Handle rate limit and other AI service errors
            error_message = str(ai_error)
            print(f"AI Error: {error_message}")  # Debug logging
            
            if "rate_limit" in error_message.lower() or "429" in error_message or "Rate limit reached" in error_message:
                return generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count, 
                                               ai_error="AI service rate limit reached. Please try again later or upgrade your plan.")
            else:
                return generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count, 
                                               ai_error=f"AI service temporarily unavailable: {error_message}")
        
    except Exception as e:
        return f"Error generating summary: {str(e)}"

def generate_current_week_summary(business_id, business_name, business_type):
    """
    Generate summary for the current week (Monday to today).
    
    Args:
        business_id (int): ID of the business
        business_name (str): Name of the business
        business_type (str): Type of business
    
    Returns:
        str: AI-generated summary of the current week's feedback
    """
    try:
        from Feedback.models import Feedbacks
        
        # Calculate current week (Monday to today)
        today = timezone.now().date()
        # Get Monday of current week
        days_since_monday = today.weekday()  # Monday is 0
        week_start = today - timedelta(days=days_since_monday)
        week_end = timezone.now()
        
        # Get non-offensive feedbacks for the business within the current week
        feedbacks = Feedbacks.objects.filter(
            business_id=business_id,
            is_spam=False,  # Only non-spam feedbacks
            created_at__gte=week_start,
            created_at__lte=week_end
        ).order_by('-created_at')
        
        if not feedbacks.exists():
            return f"No feedback data available for {business_name} in the current week ({week_start.strftime('%Y-%m-%d')} to {today.strftime('%Y-%m-%d')})."
        
        # Prepare feedback data for analysis
        feedback_data = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for feedback in feedbacks:
            # Categorize sentiment
            if feedback.rating >= 4:
                positive_count += 1
            elif feedback.rating <= 2:
                negative_count += 1
            else:
                neutral_count += 1
            
            # Add feedback to analysis data
            feedback_data.append({
                'rating': float(feedback.rating),
                'comment': feedback.comment,
                'date': feedback.created_at.strftime('%Y-%m-%d'),
                'sentiment': 'positive' if feedback.rating >= 4 else 'negative' if feedback.rating <= 2 else 'neutral'
            })
        
        # Format feedback data for AI analysis
        formatted_feedback = ""
        for i, fb in enumerate(feedback_data, 1):
            # Add day of week for better temporal analysis
            feedback_date = datetime.strptime(fb['date'], '%Y-%m-%d')
            day_of_week = feedback_date.strftime('%A')
            
            formatted_feedback += f"FEEDBACK #{i}:\n"
            formatted_feedback += f"  • Date: {fb['date']} ({day_of_week})\n"
            formatted_feedback += f"  • Rating: {fb['rating']}/5 stars\n"
            formatted_feedback += f"  • Sentiment: {fb['sentiment']}\n"
            formatted_feedback += f"  • Customer Comment: \"{fb['comment']}\"\n\n"
        
        # Check if Groq API key is available
        if not groq_api_key:
            return generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count)
        
        try:
            # Generate summary using AI
            summary = summary_chain.invoke({
                "business_name": business_name,
                "business_type": business_type,
                "feedback_data": formatted_feedback,
                "time_period": f"Current week ({week_start.strftime('%Y-%m-%d')} to {today.strftime('%Y-%m-%d')})",
                "total_feedbacks": len(feedback_data),
                "positive_count": positive_count,
                "negative_count": negative_count,
                "neutral_count": neutral_count
            })
            
            return summary
            
        except Exception as ai_error:
            # Handle rate limit and other AI service errors
            error_message = str(ai_error)
            print(f"AI Error in current week summary: {error_message}")  # Debug logging
            
            if "rate_limit" in error_message.lower() or "429" in error_message or "Rate limit reached" in error_message:
                return generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count, 
                                               ai_error="AI service rate limit reached. Please try again later or upgrade your plan.")
            else:
                return generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count, 
                                               ai_error=f"AI service temporarily unavailable: {error_message}")
        
    except Exception as e:
        return f"Error generating current week summary: {str(e)}"

def generate_weekly_summary(business_id, business_name, business_type):
    """Generate weekly summary (current week from Monday to today)"""
    return generate_current_week_summary(business_id, business_name, business_type)

def generate_monthly_summary(business_id, business_name, business_type):
    """Generate monthly summary (30 days)"""
    return generate_feedback_summary(business_id, business_name, business_type, days=30)

def generate_custom_period_summary(business_id, business_name, business_type, days):
    """Generate summary for custom time period"""
    return generate_feedback_summary(business_id, business_name, business_type, days=days)

def generate_detailed_weekly_report(business_id, business_name, business_type, days=7):
    """
    Generate a more detailed weekly business report with additional insights.
    
    Args:
        business_id (int): ID of the business
        business_name (str): Name of the business
        business_type (str): Type of business
        days (int): Number of days to look back (default: 7)
    
    Returns:
        str: Detailed AI-generated weekly business report
    """
    try:
        from Feedback.models import Feedbacks
        
        # Calculate date range
        end_date = timezone.now()
        start_date = end_date - timedelta(days=days)
        
        # Get non-offensive feedbacks for the business within the time period
        feedbacks = Feedbacks.objects.filter(
            business_id=business_id,
            is_spam=False,  # Only non-spam feedbacks
            created_at__gte=start_date,
            created_at__lte=end_date
        ).order_by('-created_at')
        
        if not feedbacks.exists():
            return f"No feedback data available for {business_name} in the last {days} days."
        
        # Prepare detailed feedback analysis
        feedback_data = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        # Additional metrics
        total_rating = 0
        rating_distribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        daily_feedback_count = {}
        
        for feedback in feedbacks:
            # Categorize sentiment
            if feedback.rating >= 4:
                positive_count += 1
            elif feedback.rating <= 2:
                negative_count += 1
            else:
                neutral_count += 1
            
            # Track rating distribution
            rating_distribution[int(feedback.rating)] += 1
            total_rating += float(feedback.rating)
            
            # Track daily feedback count
            date_str = feedback.created_at.strftime('%Y-%m-%d')
            daily_feedback_count[date_str] = daily_feedback_count.get(date_str, 0) + 1
            
            # Add feedback to analysis data
            feedback_data.append({
                'rating': float(feedback.rating),
                'comment': feedback.comment,
                'date': feedback.created_at.strftime('%Y-%m-%d'),
                'time': feedback.created_at.strftime('%H:%M'),
                'sentiment': 'positive' if feedback.rating >= 4 else 'negative' if feedback.rating <= 2 else 'neutral'
            })
        
        # Calculate additional metrics
        average_rating = float(total_rating / len(feedback_data)) if feedback_data else 0.0
        busiest_day = max(daily_feedback_count.items(), key=lambda x: x[1]) if daily_feedback_count else None
        
        # Format detailed feedback data for AI analysis
        formatted_feedback = ""
        formatted_feedback += f"WEEKLY FEEDBACK ANALYSIS FOR {business_name.upper()}\n"
        formatted_feedback += f"Analysis Period: {days} days ({start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')})\n\n"
        
        formatted_feedback += f"SUMMARY STATISTICS:\n"
        formatted_feedback += f"• Total Feedbacks: {len(feedback_data)}\n"
        formatted_feedback += f"• Average Rating: {average_rating:.2f}/5\n"
        formatted_feedback += f"• Positive Feedbacks: {positive_count} ({positive_count/len(feedback_data)*100:.1f}%)\n"
        formatted_feedback += f"• Negative Feedbacks: {negative_count} ({negative_count/len(feedback_data)*100:.1f}%)\n"
        formatted_feedback += f"• Neutral Feedbacks: {neutral_count} ({neutral_count/len(feedback_data)*100:.1f}%)\n"
        formatted_feedback += f"• Busiest Day: {busiest_day[0]} ({busiest_day[1]} feedbacks)\n\n"
        
        formatted_feedback += f"RATING DISTRIBUTION:\n"
        for rating, count in rating_distribution.items():
            percentage = (count / len(feedback_data)) * 100 if feedback_data else 0
            formatted_feedback += f"• {rating} stars: {count} feedbacks ({percentage:.1f}%)\n"
        formatted_feedback += "\n"
        
        formatted_feedback += f"DETAILED FEEDBACK DATA:\n"
        for i, fb in enumerate(feedback_data, 1):
            # Add day of week for better temporal analysis
            feedback_date = datetime.strptime(fb['date'], '%Y-%m-%d')
            day_of_week = feedback_date.strftime('%A')
            
            formatted_feedback += f"FEEDBACK #{i}:\n"
            formatted_feedback += f"  • Date & Time: {fb['date']} ({day_of_week}) at {fb['time']}\n"
            formatted_feedback += f"  • Rating: {fb['rating']}/5 stars\n"
            formatted_feedback += f"  • Sentiment: {fb['sentiment']}\n"
            formatted_feedback += f"  • Customer Comment: \"{fb['comment']}\"\n\n"
        
        # Generate detailed summary using AI
        summary = summary_chain.invoke({
            "business_name": business_name,
            "business_type": business_type,
            "feedback_data": formatted_feedback,
            "time_period": f"Last {days} days",
            "total_feedbacks": len(feedback_data),
            "positive_count": positive_count,
            "negative_count": negative_count,
            "neutral_count": neutral_count
        })
        
        return summary
        
    except Exception as e:
        return f"Error generating detailed weekly report: {str(e)}"

def generate_fallback_summary(business_name, feedback_data, positive_count, negative_count, neutral_count, ai_error=None):
    """
    Generate a basic summary when AI service is unavailable.
    
    Args:
        business_name (str): Name of the business
        feedback_data (list): List of feedback dictionaries
        positive_count (int): Number of positive feedbacks
        negative_count (int): Number of negative feedbacks
        neutral_count (int): Number of neutral feedbacks
        ai_error (str): Error message from AI service
    
    Returns:
        str: Basic summary without AI analysis
    """
    total_feedbacks = len(feedback_data)
    
    # Calculate average rating
    if feedback_data:
        avg_rating = sum(fb['rating'] for fb in feedback_data) / len(feedback_data)
    else:
        avg_rating = 0
    
    # Get recent feedback comments for more detailed analysis
    recent_comments = []
    if feedback_data:
        # Get the most recent 5 feedbacks
        recent_feedbacks = sorted(feedback_data, key=lambda x: x.get('date', ''), reverse=True)[:5]
        recent_comments = [fb['comment'] for fb in recent_feedbacks if fb.get('comment')]
    
    # Calculate percentages
    pos_percent = (positive_count/total_feedbacks*100) if total_feedbacks > 0 else 0
    neg_percent = (negative_count/total_feedbacks*100) if total_feedbacks > 0 else 0
    neu_percent = (neutral_count/total_feedbacks*100) if total_feedbacks > 0 else 0
    
    # Determine satisfaction level
    if avg_rating >= 4:
        satisfaction = "strong satisfaction"
        satisfaction_level = "High"
        recommendation = "Continue maintaining high service standards"
        action_item = "Maintain current service quality"
        insight = "Continue building on strong customer relationships"
        summary_text = "Customer satisfaction remains strong"
    elif avg_rating >= 3:
        satisfaction = "mixed experiences"
        satisfaction_level = "Moderate"
        recommendation = "Monitor feedback trends and maintain current service levels"
        action_item = "Address specific customer concerns mentioned in feedback"
        insight = "Maintain consistent service delivery"
        summary_text = "Customer feedback shows room for improvement"
    else:
        satisfaction = "areas needing attention"
        satisfaction_level = "Needs Improvement"
        recommendation = "Focus on addressing customer concerns"
        action_item = "Address specific customer concerns mentioned in feedback"
        insight = "Implement systematic improvements based on customer feedback"
        summary_text = "Focus on addressing customer concerns"
    
    # Generate basic summary
    summary = f"""WEEKLY OVERVIEW
{business_name} received {total_feedbacks} customer feedbacks this week with an average rating of {avg_rating:.1f}/5 stars.

SENTIMENT ANALYSIS
• Positive feedbacks: {positive_count} ({pos_percent:.1f}%)
• Negative feedbacks: {negative_count} ({neg_percent:.1f}%)
• Neutral feedbacks: {neutral_count} ({neu_percent:.1f}%)

KEY EVENTS & THEMES
Customer feedback shows {positive_count} positive experiences and {negative_count} areas for improvement this week.

CUSTOMER EXPERIENCE HIGHLIGHTS
Recent customer feedback indicates {satisfaction} based on the {total_feedbacks} reviews received.

BUSINESS PERFORMANCE INDICATORS
• Average Rating: {avg_rating:.1f}/5 stars
• Total Reviews: {total_feedbacks}
• Customer Satisfaction: {satisfaction_level}

STRATEGIC RECOMMENDATIONS
{recommendation}.

PRIORITY ACTION ITEMS
1. Review recent customer feedback for improvement opportunities
2. {action_item}
3. Monitor feedback trends for continuous improvement

LONG-TERM STRATEGIC INSIGHTS
{insight}.

EXECUTIVE SUMMARY
{business_name} received {total_feedbacks} feedbacks this week with an average rating of {avg_rating:.1f}/5. {summary_text}.

Note: {ai_error if ai_error else 'AI analysis temporarily unavailable - basic summary provided'}"""
    
    return summary

# Test function (uncomment to test)
# def test_summary():
#     test_summary = generate_feedback_summary(
#         business_id=1,
#         business_name="Test Restaurant",
#         business_type="FOOD",
#         days=7
#     )
#     print("Generated Summary:")
#     print(test_summary)

# if __name__ == "__main__":
#     test_summary()
