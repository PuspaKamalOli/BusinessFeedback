from django.db import models
from User.models import Users
from Business.models import Businesses
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class Feedbacks(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE)
    business = models.ForeignKey(Businesses, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        default=Decimal('0.0')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    sentiment = models.CharField(max_length=10, choices=[('POS', 'Positive'), ('NEG', 'Negative'), ('NEU', 'Neutral')], null=True)
    is_spam = models.BooleanField(default=False)
    is_blocked = models.BooleanField(default=False)
    is_useful = models.BooleanField(default=True)  # New field for feedback usefulness

    def save(self, *args, **kwargs):
        import logging
        logger = logging.getLogger('BusinessFeedback')
        
        try:
            from AI.services.translate import translate_text
            from AI.services.profanity import detect_offensive_content
            from AI.services.attitude import classify_sentiment
            from AI.services.usefulness import classify_usefulness

            # Step 1: Translate if needed
            try:
                translated_comment = translate_text(self.comment)
                self.comment = translated_comment  # Store the translated comment
            except Exception as e:
                logger.warning(f"Translation failed for comment: {e}")
                # Keep original comment if translation fails
                translated_comment = self.comment

            # Step 2: Profanity check
            try:
                profanity_result = detect_offensive_content(translated_comment)
                # Convert profanity result to boolean for is_spam field
                if profanity_result and profanity_result.lower() == "offensive":
                    self.is_spam = True
                else:
                    self.is_spam = False
            except Exception as e:
                logger.warning(f"Profanity detection failed: {e}")
                self.is_spam = False  # Default to not spam if detection fails

            # Step 3: Sentiment analysis (only if not profane)
            if not self.is_spam:
                try:
                    sentiment = classify_sentiment(translated_comment)
                    if sentiment and sentiment.startswith('pos'):
                        self.sentiment = 'POS'
                    elif sentiment and sentiment.startswith('neg'):
                        self.sentiment = 'NEG'
                    else:
                        self.sentiment = 'NEU'
                except Exception as e:
                    logger.warning(f"Sentiment analysis failed: {e}")
                    self.sentiment = 'NEU'  # Default to neutral if analysis fails
            else:
                self.sentiment = None

            # Step 4: Usefulness analysis (only if not profane)
            if not self.is_spam:
                try:
                    # Get business type from the business model
                    business_type = getattr(self.business, 'category', 'business')
                    business_name = getattr(self.business, 'name', '')
                    
                    usefulness = classify_usefulness(translated_comment, business_type, business_name)
                    self.is_useful = usefulness and usefulness.startswith('useful')
                except Exception as e:
                    logger.warning(f"Usefulness analysis failed: {e}")
                    self.is_useful = True  # Default to useful if analysis fails
            else:
                self.is_useful = False  # Spam is not useful

        except Exception as e:
            # If AI processing fails completely, set safe default values
            logger.error(f"AI processing failed completely: {e}")
            self.is_spam = False
            self.sentiment = 'NEU'  # Default to neutral instead of positive
            self.is_useful = True  # Default to useful if analysis fails

        super().save(*args, **kwargs)
        
        # Update business rating and review count after saving feedback
        self.update_business_rating()

    def update_business_rating(self):
        """Update the business's average rating and review count based on non-spam feedbacks"""
        from django.db.models import Avg, Count
        
        # Get all non-spam feedbacks for this business
        non_spam_feedbacks = Feedbacks.objects.filter(
            business=self.business,
            is_spam=False
        )
        
        # Calculate average rating and count
        stats = non_spam_feedbacks.aggregate(
            avg_rating=Avg('rating'),
            total_count=Count('id')
        )
        
        # Update the business
        self.business.rating = stats['avg_rating'] or 0.0
        self.business.reviews_count = stats['total_count'] or 0
        self.business.save(update_fields=['rating', 'reviews_count'])

    def __str__(self):
        user_name = getattr(self.user, "username", "UnknownUser")
        business_name = getattr(self.business, "name", "UnknownBusiness")
        return f"{user_name} - {business_name} - {self.rating}"