"""
File upload utilities with enhanced security
"""
import os
import hashlib
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import UploadedFile
from django.conf import settings
import logging

# Try to import optional dependencies
try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import magic
    MAGIC_AVAILABLE = True
except ImportError:
    import mimetypes
    MAGIC_AVAILABLE = False

logger = logging.getLogger('BusinessFeedback')

# Allowed file types and their MIME types
ALLOWED_IMAGE_TYPES = {
    'image/jpeg': ['.jpg', '.jpeg'],
    'image/png': ['.png'],
    'image/gif': ['.gif'],
    'image/webp': ['.webp'],
}

ALLOWED_DOCUMENT_TYPES = {
    'application/pdf': ['.pdf'],
    'text/plain': ['.txt'],
    'application/msword': ['.doc'],
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
}

# Maximum file sizes (in bytes)
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB
MAX_DOCUMENT_SIZE = 10 * 1024 * 1024  # 10MB
MAX_AVATAR_SIZE = 2 * 1024 * 1024  # 2MB

# Dangerous file extensions to block
DANGEROUS_EXTENSIONS = {
    '.exe', '.bat', '.cmd', '.com', '.pif', '.scr', '.vbs', '.js', '.jar',
    '.php', '.asp', '.aspx', '.jsp', '.py', '.rb', '.pl', '.sh', '.ps1',
    '.sql', '.dll', '.so', '.dylib', '.app', '.deb', '.rpm', '.msi'
}

def validate_file_type(file, allowed_types):
    """
    Validate file type using both extension and MIME type
    """
    if not isinstance(file, UploadedFile):
        raise ValidationError("Invalid file type")
    
    # Get file extension
    file_extension = os.path.splitext(file.name)[1].lower()
    
    # Check for dangerous extensions
    if file_extension in DANGEROUS_EXTENSIONS:
        raise ValidationError(f"File type {file_extension} is not allowed")
    
    # Read file content to detect MIME type
    file.seek(0)
    file_content = file.read(1024)  # Read first 1KB
    file.seek(0)  # Reset file pointer
    
    # Use python-magic to detect MIME type if available, otherwise use fallback
    if MAGIC_AVAILABLE:
        try:
            detected_mime = magic.from_buffer(file_content, mime=True)
        except Exception as e:
            logger.warning(f"Could not detect MIME type with magic: {e}")
            detected_mime = file.content_type
    else:
        # Fallback to mimetypes module
        try:
            detected_mime, _ = mimetypes.guess_type(file.name)
            if not detected_mime:
                detected_mime = file.content_type
        except Exception as e:
            logger.warning(f"Could not detect MIME type: {e}")
            detected_mime = file.content_type
    
    # Validate MIME type
    if detected_mime not in allowed_types:
        raise ValidationError(f"File type {detected_mime} is not allowed")
    
    # Validate extension matches MIME type
    if file_extension not in allowed_types[detected_mime]:
        raise ValidationError(f"File extension {file_extension} does not match file type")
    
    return True

def validate_file_size(file, max_size):
    """
    Validate file size
    """
    if file.size > max_size:
        size_mb = max_size / (1024 * 1024)
        raise ValidationError(f"File size exceeds maximum allowed size of {size_mb}MB")
    
    return True

def validate_image_file(file):
    """
    Validate image file with additional security checks
    """
    # Validate file type
    validate_file_type(file, ALLOWED_IMAGE_TYPES)
    
    # Validate file size
    validate_file_size(file, MAX_IMAGE_SIZE)
    
    # Additional image validation using PIL if available
    if PIL_AVAILABLE:
        try:
            file.seek(0)
            with Image.open(file) as img:
                # Check image dimensions
                width, height = img.size
                if width > 4000 or height > 4000:
                    raise ValidationError("Image dimensions too large (max 4000x4000)")
                
                if width < 10 or height < 10:
                    raise ValidationError("Image dimensions too small (min 10x10)")
                
                # Verify it's actually an image
                img.verify()
            
            file.seek(0)  # Reset file pointer
            return True
            
        except Exception as e:
            raise ValidationError(f"Invalid image file: {str(e)}")
    else:
        # If PIL is not available, just do basic validation
        logger.warning("PIL not available, skipping advanced image validation")
        return True

def validate_document_file(file):
    """
    Validate document file
    """
    # Validate file type
    validate_file_type(file, ALLOWED_DOCUMENT_TYPES)
    
    # Validate file size
    validate_file_size(file, MAX_DOCUMENT_SIZE)
    
    return True

def validate_avatar_file(file):
    """
    Validate avatar/profile picture file
    """
    # Validate as image
    validate_image_file(file)
    
    # Additional avatar-specific validation
    validate_file_size(file, MAX_AVATAR_SIZE)
    
    # Check if it's a square image (recommended for avatars)
    try:
        file.seek(0)
        with Image.open(file) as img:
            width, height = img.size
            aspect_ratio = width / height
            if aspect_ratio < 0.8 or aspect_ratio > 1.2:
                logger.warning(f"Avatar image is not square (ratio: {aspect_ratio:.2f})")
        
        file.seek(0)
        return True
        
    except Exception as e:
        raise ValidationError(f"Invalid avatar file: {str(e)}")

def sanitize_filename(filename):
    """
    Sanitize filename to prevent directory traversal and other attacks
    """
    # Remove path components
    filename = os.path.basename(filename)
    
    # Remove or replace dangerous characters
    dangerous_chars = ['..', '/', '\\', ':', '*', '?', '"', '<', '>', '|']
    for char in dangerous_chars:
        filename = filename.replace(char, '_')
    
    # Limit filename length
    name, ext = os.path.splitext(filename)
    if len(name) > 100:
        name = name[:100]
    
    return name + ext

def generate_secure_filename(original_filename, user_id=None):
    """
    Generate a secure filename using hash
    """
    # Get file extension
    _, ext = os.path.splitext(original_filename)
    ext = ext.lower()
    
    # Create hash from filename, timestamp, and user_id
    hash_input = f"{original_filename}_{user_id}_{os.urandom(16).hex()}"
    file_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]
    
    return f"{file_hash}{ext}"

def get_upload_path(instance, filename, upload_to):
    """
    Generate upload path with security considerations
    """
    # Sanitize filename
    safe_filename = sanitize_filename(filename)
    
    # Generate secure filename
    secure_filename = generate_secure_filename(safe_filename, getattr(instance, 'id', None))
    
    # Create path with date-based directory structure
    import datetime
    date_path = datetime.datetime.now().strftime('%Y/%m/%d')
    
    return os.path.join(upload_to, date_path, secure_filename)

def clean_old_files(directory, days_old=30):
    """
    Clean up old uploaded files
    """
    import datetime
    import shutil
    
    cutoff_date = datetime.datetime.now() - datetime.timedelta(days=days_old)
    cleaned_count = 0
    
    try:
        for root, dirs, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                file_time = datetime.datetime.fromtimestamp(os.path.getmtime(file_path))
                
                if file_time < cutoff_date:
                    try:
                        os.remove(file_path)
                        cleaned_count += 1
                        logger.info(f"Cleaned old file: {file_path}")
                    except Exception as e:
                        logger.error(f"Could not remove file {file_path}: {e}")
        
        # Remove empty directories
        for root, dirs, files in os.walk(directory, topdown=False):
            for dir_name in dirs:
                dir_path = os.path.join(root, dir_name)
                try:
                    if not os.listdir(dir_path):  # Directory is empty
                        os.rmdir(dir_path)
                        logger.info(f"Removed empty directory: {dir_path}")
                except Exception as e:
                    logger.error(f"Could not remove directory {dir_path}: {e}")
        
        logger.info(f"File cleanup completed. Removed {cleaned_count} files.")
        return cleaned_count
        
    except Exception as e:
        logger.error(f"Error during file cleanup: {e}")
        return 0

def scan_file_for_malware(file_path):
    """
    Basic malware scanning (placeholder for actual antivirus integration)
    """
    # This is a placeholder - in production, integrate with actual antivirus
    # For now, we'll do basic checks
    
    try:
        with open(file_path, 'rb') as f:
            content = f.read(1024)  # Read first 1KB
            
            # Check for common malware signatures (very basic)
            suspicious_patterns = [
                b'<script>',
                b'javascript:',
                b'eval(',
                b'exec(',
                b'system(',
                b'cmd.exe',
                b'powershell',
            ]
            
            for pattern in suspicious_patterns:
                if pattern in content.lower():
                    logger.warning(f"Suspicious content detected in {file_path}")
                    return False
        
        return True
        
    except Exception as e:
        logger.error(f"Error scanning file {file_path}: {e}")
        return False

# Custom file upload handlers
class SecureImageField:
    """
    Custom image field with security validation
    """
    def __init__(self, max_size=MAX_IMAGE_SIZE, allowed_types=None):
        self.max_size = max_size
        self.allowed_types = allowed_types or ALLOWED_IMAGE_TYPES
    
    def __call__(self, value):
        if value:
            validate_image_file(value)
        return value

class SecureDocumentField:
    """
    Custom document field with security validation
    """
    def __init__(self, max_size=MAX_DOCUMENT_SIZE, allowed_types=None):
        self.max_size = max_size
        self.allowed_types = allowed_types or ALLOWED_DOCUMENT_TYPES
    
    def __call__(self, value):
        if value:
            validate_document_file(value)
        return value

class SecureAvatarField:
    """
    Custom avatar field with security validation
    """
    def __call__(self, value):
        if value:
            validate_avatar_file(value)
        return value
