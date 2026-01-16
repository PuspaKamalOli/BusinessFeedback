"""
Health check views for monitoring and diagnostics
"""
from django.http import JsonResponse
from django.db import connection
from django.core.cache import cache
from django.conf import settings
import logging
import os
import time
from datetime import datetime

logger = logging.getLogger('BusinessFeedback')

def health_check(request):
    """
    Basic health check endpoint
    """
    return JsonResponse({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

def detailed_health_check(request):
    """
    Detailed health check with system status
    """
    health_status = {
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0',
        'checks': {}
    }
    
    # Database check
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            health_status['checks']['database'] = {
                'status': 'healthy',
                'response_time': '< 1ms'
            }
    except Exception as e:
        health_status['checks']['database'] = {
            'status': 'unhealthy',
            'error': str(e)
        }
        health_status['status'] = 'unhealthy'
    
    # Cache check
    try:
        start_time = time.time()
        cache.set('health_check', 'test', 10)
        cache.get('health_check')
        response_time = round((time.time() - start_time) * 1000, 2)
        
        health_status['checks']['cache'] = {
            'status': 'healthy',
            'response_time': f'{response_time}ms'
        }
    except Exception as e:
        health_status['checks']['cache'] = {
            'status': 'unhealthy',
            'error': str(e)
        }
        health_status['status'] = 'unhealthy'
    
    # Disk space check
    try:
        statvfs = os.statvfs(settings.MEDIA_ROOT if hasattr(settings, 'MEDIA_ROOT') else '/')
        free_space = statvfs.f_frsize * statvfs.f_bavail
        total_space = statvfs.f_frsize * statvfs.f_blocks
        free_percentage = (free_space / total_space) * 100
        
        health_status['checks']['disk_space'] = {
            'status': 'healthy' if free_percentage > 10 else 'warning',
            'free_space_gb': round(free_space / (1024**3), 2),
            'free_percentage': round(free_percentage, 2)
        }
        
        if free_percentage < 10:
            health_status['status'] = 'warning'
    except Exception as e:
        health_status['checks']['disk_space'] = {
            'status': 'unhealthy',
            'error': str(e)
        }
        health_status['status'] = 'unhealthy'
    
    # Environment check
    health_status['checks']['environment'] = {
        'debug': settings.DEBUG,
        'allowed_hosts': settings.ALLOWED_HOSTS,
        'database_engine': settings.DATABASES['default']['ENGINE']
    }
    
    return JsonResponse(health_status)

def readiness_check(request):
    """
    Readiness check for load balancers
    """
    try:
        # Check if database is accessible
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        
        # Check if cache is accessible
        cache.set('readiness_check', 'test', 5)
        cache.get('readiness_check')
        
        return JsonResponse({
            'status': 'ready',
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Readiness check failed: {e}")
        return JsonResponse({
            'status': 'not_ready',
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }, status=503)

def liveness_check(request):
    """
    Liveness check for container orchestration
    """
    return JsonResponse({
        'status': 'alive',
        'timestamp': datetime.now().isoformat(),
        'uptime': 'running'
    })
