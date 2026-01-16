from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from Business.models import Businesses

class Command(BaseCommand):
    help = 'Fix businesses that don\'t have owners set'

    def handle(self, *args, **options):
        # Find businesses without owners
        businesses_without_owners = Businesses.objects.filter(owner__isnull=True)
        
        self.stdout.write(f'Found {businesses_without_owners.count()} businesses without owners')
        
        if businesses_without_owners.count() == 0:
            self.stdout.write(self.style.SUCCESS('All businesses have owners set!'))
            return
        
        # Try to match businesses with users by email
        fixed_count = 0
        for business in businesses_without_owners:
            try:
                # Try to find a user with the same email as the business contact email
                user = User.objects.get(email=business.contact_email)
                business.owner = user
                business.save()
                fixed_count += 1
                self.stdout.write(f'Fixed: {business.name} -> {user.username}')
            except User.DoesNotExist:
                self.stdout.write(
                    self.style.WARNING(f'No user found for business: {business.name} (email: {business.contact_email})')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Error fixing {business.name}: {e}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully fixed {fixed_count} businesses')
        )
        
        # Show remaining businesses without owners
        remaining = Businesses.objects.filter(owner__isnull=True).count()
        if remaining > 0:
            self.stdout.write(
                self.style.WARNING(f'{remaining} businesses still without owners')
            )
