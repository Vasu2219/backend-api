"""
Middleware for the Water Quality Monitoring System
"""

from .error_handler import register_error_handlers
from .auth_middleware import auth_required

__all__ = ['register_error_handlers', 'auth_required']
