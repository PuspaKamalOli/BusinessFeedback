from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
import re

def is_valid_gmail(email):
    """Check if email is a valid Gmail address"""
    gmail_pattern = r'^[a-zA-Z0-9._%+-]+@gmail\.com$'
    return re.match(gmail_pattern, email) is not None

def send_otp_email(email, otp_code, user_type="user"):
    """Send OTP verification email"""
    try:
        subject = f'BusinessFeedback - {user_type.title()} Registration OTP Verification'
        
        # Create HTML email content
        html_message = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0; }}
                .content {{ background: #f9f9f9; padding: 30px; border-radius: 0 0 10px 10px; }}
                .otp-box {{ background: #667eea; color: white; padding: 20px; text-align: center; border-radius: 10px; margin: 20px 0; }}
                .otp-code {{ font-size: 32px; font-weight: bold; letter-spacing: 5px; }}
                .footer {{ text-align: center; margin-top: 20px; color: #666; font-size: 14px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🔐 BusinessFeedback</h1>
                    <p>Email Verification</p>
                </div>
                <div class="content">
                    <h2>Hello!</h2>
                    <p>Thank you for registering with BusinessFeedback. To complete your {user_type} registration, please verify your email address using the OTP code below:</p>
                    
                    <div class="otp-box">
                        <p style="margin: 0 0 10px 0;">Your verification code is:</p>
                        <div class="otp-code">{otp_code}</div>
                    </div>
                    
                    <p><strong>Important:</strong></p>
                    <ul>
                        <li>This code will expire in 10 minutes</li>
                        <li>Do not share this code with anyone</li>
                        <li>If you didn't request this, please ignore this email</li>
                    </ul>
                    
                    <p>If you have any questions, feel free to contact our support team.</p>
                    
                    <p>Best regards,<br>The BusinessFeedback Team</p>
                </div>
                <div class="footer">
                    <p>© 2025 BusinessFeedback. All rights reserved.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        # Create plain text version
        plain_message = f"""
        BusinessFeedback - {user_type.title()} Registration OTP Verification
        
        Hello!
        
        Thank you for registering with BusinessFeedback. To complete your {user_type} registration, please verify your email address using the OTP code below:
        
        Your verification code is: {otp_code}
        
        Important:
        - This code will expire in 10 minutes
        - Do not share this code with anyone
        - If you didn't request this, please ignore this email
        
        If you have any questions, feel free to contact our support team.
        
        Best regards,
        The BusinessFeedback Team
        
        © 2025 BusinessFeedback. All rights reserved.
        """
        
        # Send email
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            html_message=html_message,
            fail_silently=False,
        )
        
        return True
        
    except Exception as e:
        print(f"Error sending email: {e}")
        return False
