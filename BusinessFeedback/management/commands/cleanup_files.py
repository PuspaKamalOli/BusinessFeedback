"""
Management command to clean up old uploaded files
"""
from django.core.management.base import BaseCommand
from django.conf import settings
from BusinessFeedback.file_utils import clean_old_files
import os

class Command(BaseCommand):
    help = 'Clean up old uploaded files'

    def add_arguments(self, parser):
        parser.add_argument(
            '--days',
            type=int,
            default=30,
            help='Number of days old files should be before deletion (default: 30)'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be deleted without actually deleting'
        )

    def handle(self, *args, **options):
        days_old = options['days']
        dry_run = options['dry_run']
        
        self.stdout.write(
            self.style.SUCCESS(f'Starting file cleanup (files older than {days_old} days)')
        )
        
        if dry_run:
            self.stdout.write(
                self.style.WARNING('DRY RUN MODE - No files will be deleted')
            )
        
        # Get media root directory
        media_root = getattr(settings, 'MEDIA_ROOT', None)
        if not media_root:
            self.stdout.write(
                self.style.ERROR('MEDIA_ROOT not configured in settings')
            )
            return
        
        if not os.path.exists(media_root):
            self.stdout.write(
                self.style.ERROR(f'Media directory does not exist: {media_root}')
            )
            return
        
        # Clean up files
        if dry_run:
            # In dry run mode, just count files that would be deleted
            import datetime
            cutoff_date = datetime.datetime.now() - datetime.timedelta(days=days_old)
            count = 0
            
            for root, dirs, files in os.walk(media_root):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        file_time = datetime.datetime.fromtimestamp(os.path.getmtime(file_path))
                        if file_time < cutoff_date:
                            count += 1
                            self.stdout.write(f'Would delete: {file_path}')
                    except Exception as e:
                        self.stdout.write(
                            self.style.WARNING(f'Could not check file {file_path}: {e}')
                        )
            
            self.stdout.write(
                self.style.SUCCESS(f'DRY RUN: Would delete {count} files')
            )
        else:
            # Actually clean up files
            cleaned_count = clean_old_files(media_root, days_old)
            self.stdout.write(
                self.style.SUCCESS(f'Successfully cleaned up {cleaned_count} files')
            )
