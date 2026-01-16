from django.core.management.base import BaseCommand
from django.utils import timezone
from Business.models import Businesses
from AI.services.summary import generate_current_week_summary
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Generate AI summaries for all businesses based on their recent feedbacks'

    def add_arguments(self, parser):
        parser.add_argument(
            '--business-id',
            type=int,
            help='Generate summary for a specific business ID only',
        )
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force regenerate summaries even if recently updated',
        )

    def handle(self, *args, **options):
        business_id = options.get('business_id')
        force = options.get('force', False)
        
        if business_id:
            businesses = Businesses.objects.filter(id=business_id)
            if not businesses.exists():
                self.stdout.write(
                    self.style.ERROR(f'Business with ID {business_id} not found')
                )
                return
        else:
            businesses = Businesses.objects.filter(is_active=True)
        
        self.stdout.write(f'Generating AI summaries for {businesses.count()} businesses...')
        
        success_count = 0
        error_count = 0
        
        for business in businesses:
            try:
                # Check if summary was recently updated (within last 6 hours) unless forced
                if not force and business.summary_updated_at:
                    time_diff = timezone.now() - business.summary_updated_at
                    if time_diff.total_seconds() < 6 * 3600:  # 6 hours
                        self.stdout.write(
                            f'Skipping {business.name} - summary updated recently'
                        )
                        continue
                
                self.stdout.write(f'Generating summary for: {business.name}')
                
                # Generate current week AI summary
                summary = generate_current_week_summary(
                    business_id=business.id,
                    business_name=business.name,
                    business_type=business.business_type
                )
                
                # Update business with new summary
                business.ai_summary = summary
                business.summary_updated_at = timezone.now()
                business.save()
                
                success_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Summary generated for {business.name}')
                )
                
            except Exception as e:
                error_count += 1
                error_message = str(e)
                
                # Check if it's a rate limit error
                if "rate_limit" in error_message.lower() or "429" in error_message:
                    self.stdout.write(
                        self.style.WARNING(f'⚠ Rate limit reached for {business.name}. Skipping remaining businesses.')
                    )
                    break  # Stop processing if rate limit is reached
                else:
                    logger.error(f'Error generating summary for {business.name}: {error_message}')
                    self.stdout.write(
                        self.style.ERROR(f'✗ Error generating summary for {business.name}: {error_message}')
                    )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nSummary generation completed!\n'
                f'Success: {success_count}\n'
                f'Errors: {error_count}'
            )
        )
