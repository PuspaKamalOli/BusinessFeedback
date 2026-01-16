"""
Custom middleware for BusinessFeedback application
"""
import time
import logging
from django.http import JsonResponse
from django.core.cache import cache
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger('BusinessFeedback')

class RateLimitMiddleware(MiddlewareMixin):
    """
    Rate limiting middleware to prevent abuse
    """
    
    def process_request(self, request):
        # Skip rate limiting for static files and admin
        if (request.path.startswith('/static/') or 
            request.path.startswith('/media/') or 
            request.path.startswith('/admin/')):
            return None
            
        # Get client IP
        client_ip = self.get_client_ip(request)
        
        # Rate limit API endpoints
        if request.path.startswith('/api/') or request.path.startswith('/auth/'):
            return self.check_rate_limit(request, client_ip, 'api', 500, 3600)  # 500 requests per hour
        elif request.path.startswith('/Feedback/feedback/'):
            return self.check_rate_limit(request, client_ip, 'feedback', 100, 3600)  # 100 feedbacks per hour
        
        return None
    
    def get_client_ip(self, request):
        """Get client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    def check_rate_limit(self, request, client_ip, endpoint_type, limit, window):
        """Check if request exceeds rate limit"""
        cache_key = f"rate_limit:{endpoint_type}:{client_ip}"
        
        # Get current request count
        current_count = cache.get(cache_key, 0)
        
        if current_count >= limit:
            logger.warning(f"Rate limit exceeded for {client_ip} on {endpoint_type}")
            return JsonResponse({
                'error': 'Rate limit exceeded. Please try again later.',
                'retry_after': window
            }, status=429)
        
        # Increment counter
        cache.set(cache_key, current_count + 1, window)
        return None


class SecurityHeadersMiddleware(MiddlewareMixin):
    """
    Add security headers to responses
    """
    
    def process_response(self, request, response):
        # Add comprehensive security headers
        response['X-Content-Type-Options'] = 'nosniff'
        response['X-Frame-Options'] = 'DENY'
        response['X-XSS-Protection'] = '1; mode=block'
        response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
        
        # Enhanced CSP header
        csp_policy = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com https://unpkg.com; "
            "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com https://fonts.googleapis.com https://unpkg.com; "
            "font-src 'self' https://fonts.gstatic.com https://cdnjs.cloudflare.com; "
            "img-src 'self' data: https:; "
            "connect-src 'self' https://cdn.jsdelivr.net; "
            "frame-ancestors 'none';"
        )
        response['Content-Security-Policy'] = csp_policy
        
        return response


class DatabaseConnectionMiddleware(MiddlewareMixin):
    """
    Handle database connection issues gracefully
    """
    
    def process_exception(self, request, exception):
        from django.db import DatabaseError, OperationalError
        
        if isinstance(exception, (DatabaseError, OperationalError)):
            logger.error(f"Database error in {request.path}: {exception}")
            
            # Return user-friendly error for API endpoints
            if request.path.startswith('/api/'):
                return JsonResponse({
                    'error': 'Database connection issue. Please try again later.',
                    'status': 'service_unavailable'
                }, status=503)
            
            # For regular pages, let Django handle it
            return None
        
        return None


class JsonCsrfMiddleware(MiddlewareMixin):
    """
    Custom middleware to return JSON responses for CSRF errors on AJAX requests
    """
    
    def process_response(self, request, response):
        # Check if this is a CSRF error (403) and the request is AJAX
        if response.status_code == 403 and self._is_ajax_request(request):
            try:
                # Try to parse the response content to see if it's a CSRF error
                content = response.content.decode('utf-8')
                if 'CSRF' in content or 'csrf' in content.lower() or 'Forbidden' in content:
                    return JsonResponse({
                        'success': False,
                        'message': 'CSRF verification failed. Please refresh the page and try again.',
                        'error': 'CSRF_ERROR'
                    }, status=403)
            except Exception:
                pass  # If parsing fails, return original response
        
        return response
    
    def _is_ajax_request(self, request):
        """Check if request is AJAX"""
        return (
            request.headers.get('X-Requested-With') == 'XMLHttpRequest' or
            (request.content_type and (
                'application/json' in request.content_type or
                'multipart/form-data' in request.content_type
            ))
        )
